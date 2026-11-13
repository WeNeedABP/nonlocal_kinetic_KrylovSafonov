# Independent audit of harmonic variance and the product-reset commutator

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND in the stated conditional auxiliary scope.**

## Exact frozen source and scope

Audited source:

- notes/harmonic_variance_reduction_and_product_reset_commutator.md,
  HVR v1, Git blob 39f5d7e13dbbb32466bbae912a7c1c5a05834c14,
  authored by /root/native_communication.

I fetched and read the complete exact blob, then reconstructed the
physical variance identity, the product-posterior refit estimates,
the full-tail copy estimate, and the source commutator. The verdict
does not certify HVR26, which remains explicitly open. The
classical natural adjoint and linear-alpha counted reward are
hypotheses of HVR at this source version; NLA v1
869133cc5d3988fc96c9a54b1f768e4d1b76980d is a separate candidate
construction and does not become audited by reference here.

Exact supporting source material also read in full or at the
specific reconstructed argument:

- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
- CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
- RPT 5aacd0b9148bc27869f1a364911f2effb49a4aeb;
- RPI c97e547dc218923932421673fae4909986dfd7c8;
- DCA e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646.

## 1. Harmonic calibration and count chronology

For a pre-reward Markov adjoint U_t=E[Y|F_t] with 0<=Y<=1,
the hidden I belongs to {0,1} and is F_t-measurable. Therefore

    |U_t-I|=E[|Y-I||F_t]

is exact. Each actual recent weight L_h(t) is adapted. Moving
conditional expectation across that weight, then integrating,
gives HVR5 because int L_h<=h+N_A/a. This step is valid for
every h<=1, including h much smaller than the reciprocal
reset rate. It neither applies a maximal inequality nor treats
the future reward as an incoming compensator.

At each actual reset receiving stopping time, the same conditional
identity applies. Summing its nonnegative terms and using
Campbell yields HVR6. The full receiving law is needed and is
retained. The final-count native input HVR3 is a real hypothesis,
not a consequence of boundedness alone.

## 2. Exact true-variance ledger and signs

Let P be the uncolored observed law and M=P u its U-weighted
density. The functional is

    V=E U^2-int M^2/P.

It differs from int P u(1-u) by E U(1-U). The posterior maps
are contractions in L1, and t(1-t) is 1-Lipschitz on [0,1].
Thus HVR9 follows from two separate errors, each at most
E|U-I|; its constant 2 is justified.

The physical evolution of E U^2 is E Gamma_Q U because GU=0.
Reverse age therefore contributes -E Gamma_Q U. Differentiating
the posterior-information term produces

    2E(U-u)L_Q u-E Gamma_Q u
          +2E int Q Delta U Delta u.

Combining the three jump terms gives exactly

    -E int Q|Delta U-Delta u|^2.

No half-square is spent. The copy contributes +E Gamma_copy u
in reverse age. Its mean term vanishes by E[U-u|O]=0 only
because the copy row is independent of the latent sender.
The physical mean term must remain, and HVR12 retains it.

The natural generator is interpreted with its original symmetric
PV and O(|w|) odd part. Equivalently its compensated formulation
includes the explicit natural drift. No natural drift is lost
in the square identity.

For a nonharmonic field F, differentiating E F^2 produces the
additional -2E(F-u_F)GF. Thus a Bellman field with GV=-J does
indeed produce +2E(V-u_V)J with no fixed sign. HVR correctly
does not substitute that field for its harmonic U.

## 3. Refit without differentiating the coefficient

For d=u-v and the actual observed sender law, the jump product
identity gives

    E Gamma_Q d=int d^2 A_1-2E[d L_Q^z d].

The small-row paired/odd action and observation derivative
bounds give |L_Q,sm d|<=C/tau. To see the stable scaling,
split at |w|=tau^(1/sigma). The small even part is bounded by

    C(tau/a_tau)^2 int_0^(tau^(1/sigma)) r^(1-sigma)dr
       =C/tau,

and the remaining even integral by C/tau. The O(|w|) odd
coefficient has an integrable compensation factor; using the
first derivative on small marks and bounded increments on the
rest also gives at most C/tau, including sigma=1.

The signed density A_1 has the same relative bound from the
observation kernel. Thus the right side is <=C int P|d|/tau.
The same argument with the full constant tempered copy row
gives HVR16. These are energy-refit bounds, not an assumption
that derivatives of u-v are small.

The passive current for a test g is exactly
int[2g A_U-g^2 A_1]. Comparing u with v in that expression
uses only |A_U|<=CP_U/tau and |A_1|<=CP/tau. The actual
sender and its full coefficient remain fixed throughout.
This proves HVR19 at its stated same-prior scope.

## 4. Complete physical and copy tails

For small physical marks, product-posterior relative scores
imply

    |L_Q,sm v|<=C v(1-v),
    Gamma_Q,sm v<=C v^2(1-v)^2.

The binary estimate
|U-v|v(1-v)<=|I-v|^2+|U-I|
and the exact refit error bound therefore pay the remaining
small physical mean term.

For the large natural row, its COMPLETE rate is uniformly
finite. The elementary conditional inequality

    E[|U-u||O]<=2u(1-u)

for U in [0,1] pays the mean term by B^U. There is no
unproved receiving density bound here.

For the copy, the actual tempered measure has large density
comparable to <w>^(-2(d+sigma)), the same exponent as eta.
The convolution estimate eta*eta<=C eta follows by splitting
into |y|>=|z|/2 and |z-y|>=|z|/2. Together with relative
second derivatives on bounded shifts, it proves HVR17 for
the full absolute centered difference. Scaling to eta_tau,
then convolving positive measures, preserves the estimate.

The information identity under the PRODUCT output gives
E_R Gamma_copy v<=C B(R). A pointwise bound Gamma_copy v<=C
and the observed colored TV comparison then transfer this
energy to P. HVR explicitly avoids the false stronger
pointwise tail estimate by v(1-v).

Combining these estimates gives HVR20 while retaining ALL
of D_h. Its positive errors are Ch/tau^2 and
C epsilon_h/tau. No instantaneous U jump-energy payment is
silently required to estimate those two errors.

## 5. The faces and the alpha parameter order

Under the separately stated D_alpha<=C alpha premise,
HVR5 gives a common physical-strip integral of epsilon_h.
Changing variables c=L-tau before estimating shows that
its horizon integral is <=C alpha at each tau. The weighted
error is then bounded by

    C alpha[1+Z_alpha G(Z_alpha)].

With Z_alpha<=alpha^(-1/2) and G(Z_alpha)<=alpha^(-1/4),
this tends to zero at the stated rate. The h/tau^2 error
also has the displayed vanishing cost for the chosen h.

The variance/immutable comparison changes the fine budget
by at most C alpha Z_alpha and the coarse face by O(alpha).
The exact same-prior immutable fine bound remains an input.
HVR correctly preserves the weaker explicit
D_alpha Z_alpha G(Z_alpha) debit when only D_alpha->0 is
available. This distinction prevents importing the weaker
UBR alpha power into the original sharp-modulus budget.

## 6. Exact source commutator and one initial-law interface

Writing D_h=nu_h-Pi mu, direct substitution gives

    (partial_c-A_c^*+1/h)D_h
       =(A_c^* Pi-Pi A_c^*)mu_c.

When mu_0=Pi mu_0, its initial value is zero. Variation of
constants at the smooth classical stage then proves HVR23.
The current loss test is held deterministic throughout the
backward leg, so its pairing is exactly the source in HVR11.
The subsequent distributional pairing HVR24 has both terms:

    int m eta(v)[v.grad_x phi+L_Q phi]
       -int j.grad_x bar(phi).

The natural first moment makes the flux term legitimate.
The actual product collision action remains; Pi has not
been commuted through kinetic transport.

There is a concrete initial-law compatibility condition:
mu_0=B_0=m_0 tensor eta in HVR1/22. A generic older DCA
first receiver r_0 need not yield eta after the natural
transform. To realize this zero-initial-defect version,
choose the initial genuine first product receiver r_0=r;
then r_0^g=rg/a_*=eta exactly. Such a first source is
available from the same marked natural product channel,
with the original predictable sender gate and full receiver.
If a different r_0 is used, HVR23 needs the nonzero decaying
initial-defect term. The source explicitly assumes
mu_0=B_0, so this is an interface clarification, not a gap
in its stated theorem. The author was informed.

Finally conditional least squares yields HVR25 with the
posterior of U under the source. That posterior generally
does NOT have the immutable product scores used earlier.
HVR states this limitation and leaves S_h^U-D_h open.

## Verdict

No material gap found in HVR's exact harmonic ledger,
conditional physical-current reduction, or commutator
representation. The source-minus-full-square estimate
HVR26 remains unproved. This audit does not assert that
linear fidelity alone bounds that expression, and does
not claim a resolution of the authoritative target.
