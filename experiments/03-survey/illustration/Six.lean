import Std

/- A formal implication from the published counting recurrence.
   The combinatorial identification of that recurrence is a separate hypothesis. -/
theorem sixBound (a : Nat → Nat) (one : a 1 = 1) (two : a 2 = 2)
    (recurrence : ∀ n : Nat, 2 ≤ n →
        (n+1) * a (n+1) + (n-2)*a (n-1) = (6*n-3)*a n)
    (m : Nat) : a (m+1) ≤ 6^m := by
  induction m with
  | zero => simp [one]
  | succ m ih =>
    by_cases small : m = 0
    · subst m
      simp [two]
    · have e := recurrence (m+1) (by omega)
      have k : 6*(m+1)-3 ≤ (m+1+1)*6 := by omega
      have le := Nat.mul_le_mul_right (a (m+1)) k
      have b : (m+1+1)*a (m+1+1) ≤ ((m+1+1)*6)*a (m+1) := by omega
      rw [Nat.mul_assoc] at b
      have c := Nat.le_of_mul_le_mul_left b (by omega : 0 < m+1+1)
      rw [Nat.pow_succ, Nat.mul_comm (6^m) 6]
      exact Nat.le_trans c (Nat.mul_le_mul_left 6 ih)
#print axioms sixBound
