-- Lean 3 Sample File
-- このファイルはLean 3の基本的な機能を示すサンプルです

-- 1. 基本的な命題論理
theorem modus_ponens (p q : Prop) (hp : p) (hpq : p → q) : q :=
hpq hp

-- 2. 論理演算
theorem and_commutative (p q : Prop) : p ∧ q → q ∧ p :=
begin
  intro h,
  cases h with hp hq,
  split,
  { exact hq },
  { exact hp }
end

theorem or_commutative (p q : Prop) : p ∨ q → q ∨ p :=
begin
  intro h,
  cases h,
  { right, exact h },
  { left, exact h }
end

-- 3. 自然数の性質
open nat

theorem add_zero (n : ℕ) : n + 0 = n :=
rfl

theorem zero_add (n : ℕ) : 0 + n = n :=
begin
  induction n with n ih,
  { refl },
  { rw [nat.add_succ, ih] }
end

theorem add_comm (m n : ℕ) : m + n = n + m :=
begin
  induction n with n ih,
  { rw [add_zero, zero_add] },
  { rw [add_succ, ih, succ_add] }
end

-- 4. 等式の性質
theorem eq_symm {α : Type} (a b : α) : a = b → b = a :=
begin
  intro h,
  rw h
end

theorem eq_trans {α : Type} (a b c : α) : a = b → b = c → a = c :=
begin
  intros hab hbc,
  rw [hab, hbc]
end

-- 5. リストの性質
open list

theorem length_append {α : Type} (l₁ l₂ : list α) :
  length (l₁ ++ l₂) = length l₁ + length l₂ :=
begin
  induction l₁ with hd tl ih,
  { simp },
  { simp [ih, add_succ] }
end

-- 6. 関数の合成
def compose {α β γ : Type} (g : β → γ) (f : α → β) : α → γ :=
λ x, g (f x)

notation g ` ∘ ` f := compose g f

theorem compose_assoc {α β γ δ : Type} (h : γ → δ) (g : β → γ) (f : α → β) :
  h ∘ (g ∘ f) = (h ∘ g) ∘ f :=
rfl

-- 7. 帰納的データ型の定義
inductive my_nat : Type
| zero : my_nat
| succ : my_nat → my_nat

open my_nat

def my_add : my_nat → my_nat → my_nat
| m zero := m
| m (succ n) := succ (my_add m n)

-- 8. 型クラスの使用例
class has_default (α : Type) :=
(default : α)

instance : has_default ℕ := ⟨0⟩
instance : has_default bool := ⟨ff⟩

def get_default (α : Type) [has_default α] : α :=
has_default.default α

-- 9. 再帰関数の例
def factorial : ℕ → ℕ
| 0 := 1
| (n + 1) := (n + 1) * factorial n

def fibonacci : ℕ → ℕ
| 0 := 0
| 1 := 1
| (n + 2) := fibonacci n + fibonacci (n + 1)

-- 10. 簡単な証明の例
example (p q r : Prop) : (p → q) → (q → r) → p → r :=
begin
  intros hpq hqr hp,
  apply hqr,
  apply hpq,
  exact hp
end

example (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q :=
begin
  intro h,
  by_cases hp : p,
  { right,
    intro hq,
    apply h,
    split; assumption },
  { left, exact hp }
end
