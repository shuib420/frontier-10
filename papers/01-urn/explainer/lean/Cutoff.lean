import Std

/- Part of the elementary proof only. Rational numbers suffice at finite cutoffs.
   The hypotheses of uniformBound include the one-block probability inequality.
   No formalization of the probability space or of the infinite limit is claimed. -/
namespace Urn

def budget (L x : Rat) := x * (2 * L - x)

theorem oneStep (x L p : Rat) (hx : x ≤ L) (hp : p ≤ 1/2) :
    p * budget L (x+1) + (1-p) * budget L (x-1) ≤ budget L x - 1 := by
  have h := Rat.mul_nonneg (a := L-x) (b := 1-2*p) (by grind) (by grind)
  unfold budget
  grind

def scale (j : Nat) : Rat := 2^j
def clock (j : Nat) : Nat := 64 * 4^j

theorem scaleGe (j : Nat) : 1 ≤ scale j := by
  induction j with
  | zero => decide
  | succ j ih =>
    unfold scale at *
    rw [Rat.pow_succ]
    have h := Rat.mul_le_mul_of_nonneg_right (c := 2) ih (by decide)
    exact Rat.le_trans (by grind) h

theorem carry (s a b : Rat) (hs : 1 ≤ s) (ha : 0 ≤ a)
    (block : 2*s*b ≤ (2*s+1)*a) (bound : (s+2)*a ≤ 192*s) :
    (2*s+2)*b ≤ 192*(2*s) := by
  have h1 := Rat.mul_nonneg (a := s-1) (by grind) ha
  have h2 := Rat.mul_le_mul_of_nonneg_left (c := s+1) block (by grind)
  have h3 := Rat.mul_le_mul_of_nonneg_left (c := 2*s) bound (by grind)
  apply Rat.le_of_mul_le_mul_left (c := s) _ (by grind)
  grind

theorem uniformBound (A : Nat → Rat) (nonneg : ∀ n, 0 ≤ A n)
    (mono : ∀ n m, n ≤ m → A n ≤ A m)
    (init : A 64 ≤ 64)
    (block : ∀ j, 2 * scale j * A (clock (j+1)) ≤ (2 * scale j + 1) * A (clock j))
    (n : Nat) : A n ≤ 192 := by
  have inv (j : Nat) : (scale j+2) * A (clock j) ≤ 192 * scale j := by
    induction j with
    | zero =>
      have e : clock 0 = 64 := rfl
      have f : scale 0 = 1 := by decide
      rw [e, f]
      grind
    | succ j ih =>
      have eq : scale (j+1) = 2 * scale j := by
        unfold scale
        rw [Rat.pow_succ]
        grind
      rw [eq]
      exact carry _ _ _ (scaleGe j) (nonneg _) (block j) ih
  have cover (j : Nat) : j+1 ≤ clock j := by
    induction j with
    | zero => decide
    | succ j ih =>
      unfold clock at *
      rw [Nat.pow_succ]
      omega
  have h := inv n
  have x := nonneg (clock n)
  have y := scaleGe n
  have z : A (clock n) ≤ 192 := by
    apply Rat.le_of_mul_le_mul_left (c := scale n) _ (by grind)
    grind
  have h' := mono n (clock n) (Nat.le_trans (Nat.le_succ n) (cover n))
  grind

#print axioms oneStep
#print axioms uniformBound
end Urn
