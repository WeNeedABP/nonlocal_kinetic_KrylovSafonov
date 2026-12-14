# Independent audit of APR37's positive reserve at every penalty

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Audited source: `../notes/root_positive_hinge_reserve_at_every_penalty.md`,
exact Git blob **cbd1fe571124ce29b1371e53141be49c2bcabf7a**.
Verdict: **NO_GAP_FOUND in the finite-increment inequality and its
stated same-law current consequence**. This is a written mathematical
audit, not formal verification or a target theorem.

## 1. Read scope

I read the full frozen APR source; my own LGR37 source and the root's
matching audit; the full HCC37 source, previously independently audited
by me; and the full new LGI37 and LSI37 sources at the exact blobs
`ceb68c0b727325b877f93335ab1f4cf7ca3f358b` and
`230800c14d2ffd018dcbcc50c7f06d5626e23cad`. The new finite-increment
proof below is independently reconstructed. For APR A6 the declared
antecedent is precisely LSI S11 on the LGI-selected law; this audit
checks the new reserve allocation and every coefficient in that
substitution. It does not purport to be a second full audit of the
entire LSI/SLO construction or all of HNG's antecedents.

## 2. Three-point inequality and its numerical constant

For f(x)=sum_i(x_i)_+^2, its exact scalar Bregman remainder is
(x'_+-x_+)^2+2x_+(-x')_+. Hence
|grad f(v)-grad f(u)|^2<=4 B_f(v,u), and the 2-Lipschitz gradient
gives B_f(y,z)<=|y-z|^2. The exact three-point identity has the
cross term +(grad f(z)-grad f(x)).(y-z), with the sign used in APR.
Cauchy--Schwarz therefore yields

    B_f(y,x)<=[sqrt(B_f(z,x))+|y-z|]^2.

For APR's x,y,z, the left side is exactly the frozen-sender-height
decision Bregman, and |y-z|=2|Delta a|. The scalar inequality

    (u+2v)^2<=(1+4/R)(u^2+R v^2), R>0,

has the correct constant. The right-hand bracket is the complete
joint (a,theta) Bregman of phi+R sum_i a_i^2. Thus the coefficient
R/(R+4) is valid for every positive R, including R below four.
No small-increment or same-active-set restriction was used.

In one interior active slot, minimizing
(2 Delta a-s Delta theta)^2+R(Delta a)^2 over Delta a gives
R/(R+4)(Delta theta)^2. Small increments realizing this are available
inside an active branch, so the claimed universal constant cannot
be increased on the basis of only this quadratic information.

## 3. Return to actual height coordinates

The composite loss uses the exact convex a_i(h_i)=(1-h_i/(2L))_+.
Its outer derivative in a_i is 4P_i+2R a_i>=0. The finite composite
Bregman equals its affine-coordinate Bregman plus that sender
derivative times the convex remainder of a_i. This additional term
is nonnegative, including all height-cutoff crossings. At h_i=2L,
theta in [-1,1] gives P_i=a_i=0, so the potentially ambiguous inner
derivative is multiplied by zero. The actual C1 composite derivative
and the finite increment are therefore consistent at the threshold.

Consequently APR A1 is the actual height-coordinate inequality
B_joint+R B_g>=R/(R+4) D_theta. It is not only an inequality for
auxiliary a coordinates or for a frozen receiving height.

## 4. Source, floor allocation, and whole copy

The exact derivative of a_i^2 in h_i is -a_i/L. Combining the
actual source inequality A_q h_i<=-eta-delta J_i with the full
convex receiving remainder gives APR A5 with source coefficient
R/L and the full one-jump B_g integral. The chosen q is unchanged;
the term is added in the analysis after selection. No new raw
optimality claim is needed for that addition.

LSI S11 retains the entire constant floor a E B_1. Since q>=a,
the additional R int q B_g is at least a R int B_g. At each source,
output, and physical mark these two terms combine by A1 into
a R/(R+4) D_theta. The kernel integrates to one in the source-only
B_g term, so the source/output form used for this allocation is exact.

Substituting this allocation into LSI S11 leaves its source terms
unchanged: a zeta J_j and (pi+zeta)[(delta+kappa_h)J_i+2eta]. It adds
the R/L source from A5 and retains the same
C[Q_0+sqrt(Q_0 Q_ref/(zeta L))] positive-risk clock. These are exactly
APR A6's coefficients. The source-only g term has zero covariance
copy. The original hinge copy therefore appears once, with no
second favorable adaptation or extra multiplier gain added.

## 5. Scope and remaining gate

The endpoint charge zeta M+R M/L follows from the same actual
height ledger. APR correctly retains the clock of Fbar, whereas
the signed gauge is Fbar-zeta E(D+u)-R Gbar. At a first zero their
difference can be nonzero. The positive reserve does not repair
that mismatch by itself. In particular, sending R to zero changes
the reserve and any observer constants required to pay its copy.

I request no correction to the audited bytes. The new positive
finite reserve is established at its stated scope; the unrestricted
target and signed-gauge propagation remain open.
