# Absolute-height activity: exact two-resource dual and its reference obstruction

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **AHD34**.
Status: a finite-program variation and an exact regularization
obligation. The strict-curvature selector mechanism is inherited,
not claimed as new. This note does not transplant KPC to the
new value equation.

Version provenance: the first exact source
**73743dd96dd1798bd41aa3d8bdb173280b4b9ffd** is preserved in
`versions/mollification_absolute_height_activity_73743dd.md`.
The following direct source/activity comparison was independently
identified by `/root/native_challenge` during its audit.

Complete prior sources recovered and read: SAC28
`research/2026-11-17-evening-continuation/notes/material_bounded_hinge_strict_absolute_curvature_drift.md`,
**0a22dbb8a01d3f61706da22733dc219b4af7ee5f**, and its full audit
**539e560a1b1e04893140762c71634ad041a85843**. SAC concerns its
specified bounded hinges and actual common OHR/SFR law. The
full-height endpoint calculation below is written explicitly
rather than identifying that historical law with a new GOC law.
GOC34 **b6a1c46483001788ec0759b01f75c2ca90599b78** and KPC34
**8389b2011f5979d20aa244dada5a10901b317f41** were also read.

## 1. A reference-feasible additional linear resource

Let F_i>=0 be the complete classical own height and
A_i=(Y+L_k)F_i with |A_i|<=A_hat. Set ell=lambda/2 and
U_0=Lambda+ell. At each source use the even endpoint row

    q_min=ell on delta_w^2 F_i>=0,
    q_min=U_0 on delta_w^2 F_i<0.

Then the original k in [lambda,Lambda] satisfies, mark by mark,

    (L_qmin-L_k)F_i<=-(lambda/4) A_(F_i),
    A_(F_i)=int |delta_w^2 F_i|nu(dw).                  (A1)

The first line is the usual strict Pucci endpoint calculation:
both coefficient differences have magnitude at least ell,
and the paired generator has its factor 1/2. Consequently

    (Y+L_qmin)F_i<=A_hat-(lambda/4)A_(F_i).            (A2)

Stopped Dynkin with the true nonnegative receiving F pays its
actual integral of A_F, its own-height moment, and the full
exit. The bounded upper U_0 also pays the rate-weighted version.
At a finite classical stage use q_min only on a sufficiently
large finite annulus and ell outside. The omitted absolute
curvature is uniformly small on the fixed compact source box;
retain that explicit finite-stage debt. This gives the same
finite baseline/interlacing realization used in GOC.

Normalize the NEW activity as

    A_act(q)=(1/2)sum_i E int_live int
                               q_i|delta_w^2 F_i|nu dt. (A3)

The factor 1/2 is declared so that A3 is the absolute paired
generator-work normalization. It is linear in the occupation/
rate measures of the fixed classical experiment. Choose B
above A_act(q_min) by a fixed strict margin, and choose the
height allowance d with a strict margin over the same reference.
The actual q_min reference gives feasibility; no old optimized
law or raw-field curvature budget is reused.

The new global program maximizes the same concave overlap with
BOTH C<=d and A_act<=B. The finite GOC compactness/realization
proof applies because the additional finite-stage coefficients
are bounded. A supporting plane gives multipliers tau,eta>=0
and the genuine bound

    tau(d-C_ref)+eta(B-A_ref)<=J_opt-J_ref<=J_opt.       (A4)

This extra activity is a real restriction, uniformly in every
native and operation parameter. Directly from q>=ell, k<=Lambda
and 0<=chi<=T,

    |C(q)|
      <=(T/2)sum_i E int_live int (q_i+k)|delta^2 F_i|nu dt
      <=T(1+Lambda/ell) A_act(q).                         (A4a)

Thus a positive full source of size d requires activity at
least a structural multiple of d. A fixed activity budget B
forces |C(q)|<=C B and, by the complete stopped source identity,
the full own-height occupation is O(B+1). In particular the
growing-d NSW calibration is unavailable in this new program,
without any vanishing-duration or fixed-classical qualification.
This does not say that the old NSW construction is invalid; it
says that its large source price is excluded by this additional
resource. The old growing-allowance value parabola must not be
imported into the new feasible set.

## 2. The exact gauged backward equation

For fixed actual tests, the linear reward is

    f_i-tau chi(L_q-L_k)F_i
                     -(eta/2)int q|delta_w^2 F_i|nu.

Set psi_i=v_i-tau chi F_i and
g_i=f_i+tau chi A_i-tau F_i. At a finite controlled annulus E,
the backward mild Bellman equation is exactly

    (Y+L_ell)psi_i+g_i-(eta ell/2)A_(F_i)
        +(U-ell)/2 int_E
                     [delta_w^2 psi_i-eta|delta_w^2 F_i|]_+nu=0.
                                                               (A5)

All of the activity outside E is in the negative baseline term.
The true exterior value remains -tau chi F_i. If A3 were instead
defined without 1/2, each eta in the bracket and negative
baseline term would be replaced by 2eta. The convention cannot
be changed midway through the comparison.

The new positive penalty no longer controls (delta^2 psi)_+
by itself. In a fast-control limit its contact condition is
delta^2 psi<=eta|delta^2 F|, not velocity concavity of psi.

## 3. Why the constant-reference KPC estimate does not yet apply

Write the positive penalty in A5 as P_eta. Then

    (Y+L_ell)psi+g=(eta ell/2)A_F-P_eta.             (A6)

The new first term is nonnegative and may have no uniform
Lebesgue L1 bound. The native strict drift A2 pays A_F on the
q_min law. It does not pay A_F on the additive ell reference
whose explicit density was essential in CHR/KPC.

One can cancel the new term algebraically: if a constant-reference
potential R_F satisfies

    (Y+L_ell)R_F=-(ell/2)A_F,

then psi+eta R_F has the same signed equation as KPC. But the
size and sublinear growth of this potential require precisely

    E_ell int A_F(t,Z_t)dt

to be controlled. That is an unpaid premise, not a consequence
of A2. Defining R_F does not establish its required bound.

Comparing the Bellman equation against q_min instead does pay
the activity source by A2 and retains a nonnegative relative
Bellman slack. It loses the constant additive kernel and the
explicit Lebesgue coverage; a rough-reference regularization
theorem would still be needed. Neither alternative is free.

Adding only a multiple of F also fails to cancel both signs.
For example (Y+L_ell)(psi+c eta F) has the mark contribution

    (eta/2)[ell|delta^2 F|+c(ell-k)delta^2 F].       (A7)

For c>=1 the positive-curvature branch can have a favorable
sign, while the negative-curvature branch has coefficient
ell+c(k-ell)>0. Subtracting c eta F reverses the two branches.
Thus this simple paired-potential attempt leaves one complete
curvature sign unpaid. At an exact global minimum F=0 that
negative branch disappears, but an actual averaged-height
resource is not a global minimum/contact assertion.

The next concrete obligation is therefore a source-preserving
way to control the added A_F potential, or a regularization
argument on its genuinely paid q_min carrier. The original
unrestricted theorem and the existing original-prefix gain
obligation remain unresolved by this finite variant.

## 4. Exact rough-reference compensation and its remaining signed commutator

For precision, the preceding rough-reference option can be
carried one step further without changing laws silently. Its
relative Bellman slack P_rel is nonnegative, and

    (Y+L_qmin)psi+g-eta A_qmin+P_rel=0,
    A_qmin=(1/2)int q_min|delta^2 F|nu<=U_0 A_F/2.

Choose c>=2U_0/lambda and put Phi=psi+c eta F. The actual
strict drift A2 then gives

    (Y+L_qmin)Phi+g-c eta A_i+P_rel<=0.              (A8)

At a finite reference annulus retain the already declared
c eta times its omitted-curvature debt on the right. Thus
there really is a compensated supersolution on the PAID rough
reference carrier. Its source g-c eta A_i has the old sublinear
growth when eta/alpha is bounded. This is not the additive
reference equation required by KPC.

The conversion to ell has the exact remaining commutator

    (L_ell-L_qmin)Phi
       =-(U_0-ell)/2 int_(delta^2 F<0) delta^2 Phi nu. (A9)

For the finite-annulus reference, restrict the integral to that
annulus. The activity resource controls delta^2 F on q_min's
occupation; it does not control A9 on Lebesgue sources. Moreover,
even if the fast-control contact constraint
delta^2 psi<=eta|delta^2 F| has been obtained, then on this
negative-F branch

    delta^2 Phi<=-(c-1)eta|delta^2 F|<=0.

Consequently A9 is NONNEGATIVE, the wrong sign for dropping it
in KPC's negative-source/positive-penalty equation. Its magnitude
also contains the unbounded negative curvature of psi. This
explicitly locates the signed source/commutator left by the
otherwise valid compensation A8.

Version provenance for this last subsection: exact v2
**bcbfd8b917d143b6fb9406cc364c1f822552d8f5**, independently
audited at **af5f811d47847bc5f2e3507b4d7af87f2a7de5bf**, is
preserved in `versions/mollification_absolute_height_activity_bcbfd8b.md`.
The subsection is a new explicit refinement, not part of that
earlier audit's byte version.
