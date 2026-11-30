import Std
namespace FourierBands
/-- The positive-frequency bands of successive Rudin--Shapiro blocks
are disjoint, including the last and first occupied frequencies. -/
theorem separated (k j : Nat) (h : k < j) : 2 * 4^k - 1 < 4^j := by
  have he : 4^(k+1) ≤ 4^j := Nat.pow_le_pow_right (by decide) h
  have hp : 0 < 4^k := Nat.pow_pos (by decide)
  rw [Nat.pow_succ] at he
  omega
#print axioms separated
end FourierBands
