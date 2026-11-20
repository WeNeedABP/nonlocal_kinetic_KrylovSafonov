# A lower-reference Doob ledger retaining the true contact-height potential

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary actual-law consequence candidate; independent audit
requested. The contact potential remains on the explicitly changed
actual law. This does not establish the native communication comparison.

## 1. Exact analytic input

Use the complete lower-reference source
`mollification_lower_reference_exponential_contact_source.md`, blob
`2a172912cb70fa9ffb7fe7673eddb36bd0008b90` (LC), independently
reconstructed in `duality_audit_lower_reference_contact_exponential.md`,
blob `ed99e59fb8a840d5da04ac9770dfb24134199952`.

At one fixed guarded classical stage and a fixed forecast quadratic
metric, let W=min(U,M), h=exp(-kappa W), ell=lambda/2, and
r=sigma/2 in (0,1). On the active set let s(t,z) be the ORIGINAL
selected contact height g(t,x*,v*), and put it equal to zero on
the plateau. The proved source is

    (partial_t+L_ell)h
      >=h[-kappa S+R_exp-E_cont],                    (L1)

where

    R_exp=(kappa lambda/8)
                    int(|delta^2 W|+|delta^2 g|+G)nu,
    E_cont=C(kappa K(t))^r min(kappa s(t,z),1)^(1-r). (L2)

Both reserves are set to zero on the plateau as declared in LC.
The original receiving gap G and both different second differences
are retained. The constant-reference source passage in LC is part
of the input. On the finite fixed-metric interval, E_cont is a
bounded nonnegative measurable potential. No future-source floor
occurs, and h=1 at an exact own zero birth.

## 2. The actual law from a path-dependent integrating factor

Let P be the additive constant-ell kinetic law from a fixed point.
Define the bounded potential

    V(t,z)=kappa S(t)+E_cont(t,z),
    B_t=int_0^t V(s,Z_s)ds,
    H_t=exp(B_t)h(t,Z_t).                            (L3)

For a deterministic integrable bound on V, LC's constant-reference
passage and the ordinary finite-variation product formula show that

    H_t,   H_t-int_0^t H_s R_exp(s,Z_s)ds

are submartingales. This can also be proved by first approximating
the bounded potential in the same reference occupation measure;
its nonnegative time integral and the reference's positive-time
density give the required convergence. The original measurable
contact selection is never replaced by an independently sampled
contact law.

Write H=H0+N+A, with A predictable increasing. As in DBC31 and the
audited upper-reference Doob note, A is continuous and

    dA_t>=H_t R_exp(t,Z_t)dt.

Set

    C_t=int_0^t dA_s/H_(s-),
    D_t=H_t exp(-C_t)/H0.                            (L4)

The fixed-stage positive lower bound on h makes C legitimate.
Integration by parts makes D a positive local martingale. It is
bounded above by `exp(int ||V(t,.)||_infinity dt)/H0`, so it is a
true bounded martingale with D0=1. Define the actual law Q by this
density on the same finite path space.

Its jump density is

    q^h(t,z,w)=ell exp[-kappa(W(z+J_cw)-W(z))].       (L5)

In physical coordinates its additional small-mark velocity drift is

    b^h=int_(|w|<=1) w ell
                  [exp(-kappa(W'-W))-1]nu(dw).       (L6)

The drift is finite by the fixed-stage Lipschitz bound and sigma<2.
X'=V remains the actual path identity. The generally asymmetric row
and this drift are part of Q; it is not an original increment-even
row. Fixed-parameter bounds on the row and its square action justify
the usual direct and inverse jump likelihood constructions as well.

The potential V was used to certify the positive finite-variation
normalization. It does not appear in the jump multiplier L5.
Adding a bounded nonnegative source majorant to V changes H and A
by matching continuous factors and leaves D unchanged. Thus the
contact-sensitive estimate is on the same h-transformed law as the
coarser deterministic-majorant construction, not a new law chosen
after the estimate is read.

## 3. Exact joint source, reserve, and forward entropy identity

For an honest bounded stopping time theta, define

    K_theta=D(Q|F_theta || P|F_theta)=E_Q log D_theta.

The exact logarithm of L4 is

    log D_theta=B_theta-kappa W(theta,Z_theta)
                         +kappa W(0,z0)-C_theta.

The density is bounded, so its relative entropy is finite and
nonnegative; this identity then also gives integrability of
C_theta under Q. Its pathwise reserve lower bound yields

    kappa E_Q W(theta,Z_theta)
       +E_Q int_0^theta R_exp(t,Z_t)dt+K_theta
      <=kappa W(0,z0)+E_Q int_0^theta
                         [kappa S(t)+E_cont(t,Z_t)]dt.         (L7)

This is the actual-contact ledger. In particular, dividing by kappa
and writing R_geom=R_exp/kappa gives

    E_Q W(theta,Z_theta)+E_Q int_0^theta R_geom dt
                            +K_theta/kappa
      <=W(0,z0)+E_Q int_0^theta S(t)dt
          +C E_Q int_0^theta K(t)^r
                         min(s(t,Z_t),1/kappa)^(1-r)dt.       (L8)

The algebraic cap on the contact height in L8 is exact:

    kappa^(r-1) min(kappa s,1)^(1-r)
                                  =min(s,1/kappa)^(1-r).

The potential therefore vanishes at an actual zero contact and is
capped at the scale 1/kappa. It is not first replaced by a global
height or by the output penalty U. All quantities on the right are
integrated on the Q-law just constructed.

The stopped entropy in L7--L8 is the entropy on F_theta. It cannot
be inserted as the entropy of a later full continuation without
its additional cost. True stopping overshoots use the declared
capped W, whose value at a height exit below the cap still bounds
the actual exit height threshold from below.

## 4. Coarser consequences and the precise remaining advantage

Since the active true contact satisfies s<=U=W, the deterministic
bound s<=M is available, but loses the contact distinction. Dropping
the entropy and reserve and using concavity of x^(1-r) gives the
usual coarse stopped Bihari estimate in terms of the evolving
expected height, with coefficient C K(t)^r. If the full stopped
height/reserve sum is denoted n(t), one may bound it by

    n(t)<=W0+int_0^t S+C int_0^t K(s)^r n(s)^(1-r)ds,

and consequently

    n(t)<=[(W0+int_0^t S)^r
                                 +Cr int_0^t K(s)^r ds]^(1/r). (L9)

For an arbitrary honest stop use the active indicator inside the
source; the same concavity argument bounds it by the stopped
expectation. This is a coarse corollary, not a new assertion that
the original contact height equals W or that the penalty vanishes.

Alternatively the cap in L8 gives the deterministic height/source
debit `C kappa^(r-1)int K^r`. Both losses reproduce known types of
source certificates. The retained form L8 is stronger: it can be
used if the TRUE original contact-height population is small even
when the output penalty makes W substantially larger.

The one remaining mathematical task is to bound that actual
contact-height potential, or exploit it directly in a reference
communication comparison, without replacing its population by
an independent or terminally conditioned cohort. The current note
does not establish that additional estimate.

## 5. Provenance and scope

The normalization and true forward entropy mechanism are DBC31,
`c0d1bd246570511502885160fdc1ba1c81bde8e1`, with audit
`48076fef6b1af61a1f5e0c1b47930e051668c79c`. Their complete arguments
were read when writing the upper-reference companion
`duality_upper_reference_exponential_doob_source.md`, current blob
`f703ca48fd31206e10fc6d41f8283c43878b4954`, independently audited at
`70da904ddfd15ca3e88d07e4c38cf81f90848adb`.

The new analytic contact potential is LC, not an invention of this
Doob corollary. L7--L8 place that exact potential and the full
original receiving reserve on one explicit changed actual law,
with its entropy direction and asymmetric drift retained. No
unrestricted Holder theorem, full-contrast continuation, or
successful native parameter choice is asserted.
