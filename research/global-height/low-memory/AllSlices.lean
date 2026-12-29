import SliceCheck

/-!
Verification of all 45 packed vanishing conditions on the five divisors.
Each declaration releases the kernel's evaluation cache before the next
form. The final statement unfolds to Lavault's Carlson.Reg.BlowChecks.
-/

set_option autoImplicit false
set_option Elab.async false
set_option maxHeartbeats 0
set_option maxRecDepth 100000

namespace MagicHeight.Slices

open MSSFiniteness.Carlson.Reg

private theorem pp0 : batchOK 1 1 0 = true := by decide +kernel
private theorem pp1 : batchOK 1 1 1 = true := by decide +kernel
private theorem pp2 : batchOK 1 1 2 = true := by decide +kernel
private theorem pp3 : batchOK 1 1 3 = true := by decide +kernel
private theorem pp4 : batchOK 1 1 4 = true := by decide +kernel
private theorem pp5 : batchOK 1 1 5 = true := by decide +kernel
private theorem pp6 : batchOK 1 1 6 = true := by decide +kernel
private theorem pp7 : batchOK 1 1 7 = true := by decide +kernel
private theorem pp8 : batchOK 1 1 8 = true := by decide +kernel

theorem blow_pp (f : Fin 9) : blowCheck 1 1 f = true := by
  apply packed_batch _ _ (by decide) (by decide)
  fin_cases f
  · exact pp0
  · exact pp1
  · exact pp2
  · exact pp3
  · exact pp4
  · exact pp5
  · exact pp6
  · exact pp7
  · exact pp8

private theorem mm0 : batchOK (-1) (-1) 0 = true := by decide +kernel
private theorem mm1 : batchOK (-1) (-1) 1 = true := by decide +kernel
private theorem mm2 : batchOK (-1) (-1) 2 = true := by decide +kernel
private theorem mm3 : batchOK (-1) (-1) 3 = true := by decide +kernel
private theorem mm4 : batchOK (-1) (-1) 4 = true := by decide +kernel
private theorem mm5 : batchOK (-1) (-1) 5 = true := by decide +kernel
private theorem mm6 : batchOK (-1) (-1) 6 = true := by decide +kernel
private theorem mm7 : batchOK (-1) (-1) 7 = true := by decide +kernel
private theorem mm8 : batchOK (-1) (-1) 8 = true := by decide +kernel

theorem blow_mm (f : Fin 9) : blowCheck (-1) (-1) f = true := by
  apply packed_batch _ _ (by decide) (by decide)
  fin_cases f
  · exact mm0
  · exact mm1
  · exact mm2
  · exact mm3
  · exact mm4
  · exact mm5
  · exact mm6
  · exact mm7
  · exact mm8

private theorem zz0 : batchOK 0 0 0 = true := by decide +kernel
private theorem zz1 : batchOK 0 0 1 = true := by decide +kernel
private theorem zz2 : batchOK 0 0 2 = true := by decide +kernel
private theorem zz3 : batchOK 0 0 3 = true := by decide +kernel
private theorem zz4 : batchOK 0 0 4 = true := by decide +kernel
private theorem zz5 : batchOK 0 0 5 = true := by decide +kernel
private theorem zz6 : batchOK 0 0 6 = true := by decide +kernel
private theorem zz7 : batchOK 0 0 7 = true := by decide +kernel
private theorem zz8 : batchOK 0 0 8 = true := by decide +kernel

theorem blow_zz (f : Fin 9) : blowCheck 0 0 f = true := by
  apply packed_batch _ _ (by decide) (by decide)
  fin_cases f
  · exact zz0
  · exact zz1
  · exact zz2
  · exact zz3
  · exact zz4
  · exact zz5
  · exact zz6
  · exact zz7
  · exact zz8

private theorem pm0 : batchOK 1 (-1) 0 = true := by decide +kernel
private theorem pm1 : batchOK 1 (-1) 1 = true := by decide +kernel
private theorem pm2 : batchOK 1 (-1) 2 = true := by decide +kernel
private theorem pm3 : batchOK 1 (-1) 3 = true := by decide +kernel
private theorem pm4 : batchOK 1 (-1) 4 = true := by decide +kernel
private theorem pm5 : batchOK 1 (-1) 5 = true := by decide +kernel
private theorem pm6 : batchOK 1 (-1) 6 = true := by decide +kernel
private theorem pm7 : batchOK 1 (-1) 7 = true := by decide +kernel
private theorem pm8 : batchOK 1 (-1) 8 = true := by decide +kernel

theorem blow_pm (f : Fin 9) : blowCheck 1 (-1) f = true := by
  apply packed_batch _ _ (by decide) (by decide)
  fin_cases f
  · exact pm0
  · exact pm1
  · exact pm2
  · exact pm3
  · exact pm4
  · exact pm5
  · exact pm6
  · exact pm7
  · exact pm8

private theorem mp0 : batchOK (-1) 1 0 = true := by decide +kernel
private theorem mp1 : batchOK (-1) 1 1 = true := by decide +kernel
private theorem mp2 : batchOK (-1) 1 2 = true := by decide +kernel
private theorem mp3 : batchOK (-1) 1 3 = true := by decide +kernel
private theorem mp4 : batchOK (-1) 1 4 = true := by decide +kernel
private theorem mp5 : batchOK (-1) 1 5 = true := by decide +kernel
private theorem mp6 : batchOK (-1) 1 6 = true := by decide +kernel
private theorem mp7 : batchOK (-1) 1 7 = true := by decide +kernel
private theorem mp8 : batchOK (-1) 1 8 = true := by decide +kernel

theorem blow_mp (f : Fin 9) : blowCheck (-1) 1 f = true := by
  apply packed_batch _ _ (by decide) (by decide)
  fin_cases f
  · exact mp0
  · exact mp1
  · exact mp2
  · exact mp3
  · exact mp4
  · exact mp5
  · exact mp6
  · exact mp7
  · exact mp8

theorem all_blow_checks (x0 y0 : ℤ)
    (hx : x0 = 0 ∨ x0 = 1 ∨ x0 = -1) (hy : y0 = 0 ∨ y0 = 1 ∨ y0 = -1)
    (hc : x0 + y0 = 0 ∨ x0 + y0 = 2 ∨ x0 + y0 = -2) :
    ∀ f, blowCheck x0 y0 f = true := by
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;> try omega
  · exact blow_zz
  · exact blow_pp
  · exact blow_pm
  · exact blow_mp
  · exact blow_mm

#print axioms all_blow_checks

end MagicHeight.Slices
