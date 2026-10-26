# Complete separate reconstruction of the actual-time scalar diagnostic

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.
Candidate: `parabolic_fiber_independent_probe_20261026.md`, frozen
`0a81cf418337b0bc3bfbbef7b3e65759ae383f4e`.
Verdict: **NO_GAP_FOUND** for PFI1--PFI4 in their explicitly stated scopes.

I read the whole candidate and reconstructed its calculations below.
The author is my child agent and communicated the scalar energy idea
before sending the complete note. This is a distinct sampler's full
mathematical review, with that shared context disclosed. The author's
other reviewer also supplied the original scalar-energy observation;
the candidate accurately discloses that dependence. No formal
verification or general kinetic regularity theorem is asserted.
The proof was first reviewed at b04a2883c0625a39f821bf7f6bdca107e549a13a;
the final source only extends its verification record to include the
other reviewer's follow-up check of PFI2.1, which I have also read.

For PFI1, A=-L0 is fixed and self-adjoint on the velocity torus. Therefore
differentiating `<f,Af>` introduces no coefficient derivative, even when
a(t,v) is merely measurable. The exact energy identity and Young bound
give

    E' <= -lambda ||Af||_2^2 +2pi H^2/lambda.

The bound `E^2<=2pi M^2 ||Af||_2^2` yields the stated Riccati inequality.
Writing `k=sqrt(B/c)`, the derivative of `k+1/[c(t-s)]` is
`-1/[c(t-s)^2]`, while `-c(k+1/[c(t-s)])^2+B` is this quantity minus
`2k/(t-s)`. Hence the proposed singular function is indeed a
supersolution. It dominates any finite E(s); letting s decrease to zero
gives PFI1.2 with exactly the displayed constants. The integrated
dissipation and `f_t=-aAf+h` give PFI1.3. The entropy chain rule and
two Cauchy--Schwarz inequalities then give PFI1.5--6.

For PFI2 with h=0, the sharper estimate follows from

    ||f_t||_2^2 = integral a^2|Af|^2
                 <= Lambda integral a|Af|^2 = -(Lambda/2)E'.

This verifies the initial-layer statement and its constants directly.
It is not merely an interior estimate. Its assumptions include finite
initial stable energy and the periodic scalar-factor geometry.

For PFI3, put `I=<Af,v f_x>` and `C=[A,v]`. Self-adjointness of A,
skew-adjointness of C, and integration by parts in x give

    I=-I+<f,C f_x>=-I-<Cf,f_x>.

Thus `-2I=<Cf,f_x>`, which is the sign in PFI3.1. Under the stated
Fourier convention, C has symbol `-i c_sigma sigma eta|eta|^(sigma-2)`.
Pairing with f_x therefore gives the real symbol
`-c_sigma sigma xi eta|eta|^(sigma-2)`. Its eta singularity is locally
integrable for every sigma>0. The packet pair near (N,-1) and (-N,1)
has positive current of order N with all the listed velocity-only
quantities of order one. Choosing smooth compact Fourier packets gives
real Schwartz functions, so no boundary or integrability issue is hidden.

For PFI4, the interval `(1/4,2^(-sigma))` is nonempty precisely because
sigma<2. The two values at v=0 are

    Ag(0)=c_sigma(1-epsilon 2^sigma)>0,
    g''(0)=-1+4epsilon>0.

The positive product persists on a compact v/w patch with w bounded
away from zero. A smooth periodic-in-v, even-in-w bump q supported
there gives Q>0. The exact split between the constant stable part
and the q part proves the displayed pairing identity. A finite
sufficiently large contrast makes it positive. Finally
`f(t)=g+tL_k g`, `h(t)=-tL_k^2g` satisfies the claimed PDE exactly;
all terms are smooth periodic functions, so they are bounded on the
fixed compact time interval. This is a bounded-source realization of
the instantaneous sign, not a divergent integrated-variation family.

The limitations are material and correctly stated: periodic bounded
functions are L2, whereas arbitrary bounded whole-line functions need
not be; the energy differentiability hypothesis is retained; finite
primitive variation does not by itself imply the strict smallness
needed by SPF2; transport and general jump-labelled coefficients each
break the particular scalar dissipation calculation. The note supplies
no full-class receiving-current bound and no target counterexample.

No repair is requested for the frozen candidate.
