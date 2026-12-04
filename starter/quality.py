from lib.types import BatchAction, RuleResult, RuleSpec


def summarize_rule(rule: RuleSpec, eligible_count: int, bad_ids: list[str]) -> RuleResult:
    """Nhận đặc tả rule, số đơn vị đủ điều kiện và danh sách ID lỗi có thể lặp.
    Trả RuleResult có ID chuẩn hóa, tỷ lệ đạt, outcome, severity và action.
    Mẫu số 0 cho NO_DATA và tỷ lệ None. Báo lỗi nếu số ID lỗi phân biệt vượt mẫu số.
    Q01 có 2/3 đơn vị lỗi, tỷ lệ đạt là 1/3. Q06 có 1/20 đơn vị lỗi vẫn đạt 0,95.

    Khi bị kẹt, xem docs/PSEUDOCODE.md và Ch2 s9–s19 và Ch3 s20–s31.
    """
    bad_ids = sorted(set(bad_ids))
    if len(bad_ids) > eligible_count:
        raise ValueError("Distinct bad IDs exceed the eligible count")

    action: BatchAction
    if eligible_count == 0:
        pass_rate = None
        outcome = "NO_DATA"
        action = "WARN" if rule.severity == "WARN" else "HOLD"
    else:
        passed_count = eligible_count - len(bad_ids)
        pass_rate = passed_count / eligible_count
        meets_threshold = passed_count * 100 >= rule.threshold * eligible_count
        outcome = "PASS" if meets_threshold else "FAIL"
        action = "PASS" if meets_threshold else rule.action

    return RuleResult(rule.rule_id, eligible_count, bad_ids, pass_rate, outcome, rule.severity, action)


def decide_action(results: list[RuleResult]) -> BatchAction:
    """Nhận danh sách RuleResult của cùng lô.
    Trả BatchAction nghiêm trọng nhất theo thứ tự của rule.
    Danh sách rỗng trả PASS.
    Một kết quả WARN và một kết quả QUARANTINE cho action QUARANTINE.

    Khi bị kẹt, xem docs/PSEUDOCODE.md và Ch2 s9–s19 và Ch3 s20–s31.
    """
    action_order: tuple[BatchAction, ...] = ("PASS", "WARN", "QUARANTINE", "HOLD")
    return max((result.action for result in results), key=action_order.index, default="PASS")
