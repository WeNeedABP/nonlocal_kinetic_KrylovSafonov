# A signed sum of conditional power norms retains the gray boundary

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PNS35**. Status: exact functional, source and calibration
identities; independent audit requested. A common-row current/copy
inequality is not claimed.

## 1. Same native law and a different functional

Retain the DCC/PGC caps and the one conservative base mu of mass M:

    0<=u_i=1-f_i/H<=1,       u_0u_1=0,
    u_0+u_1=1-D/H,
    A u_i>=-C/H+(delta/H)J_(f_i).

All true receivers are kept. Fix c>=1, 0<p<=1/4, and k=c/p.
At a common Gaussian observation K define

    P=K mu,      a_i=K(u_i^k mu),
    R_i=P^(1-p)a_i^p,
    N_p=int(R_0+R_1),      F_p=N_p-M.               (N1)

This is a SUM of two base/color entropies, not FPC's product of the
two colors. The two colors use the same actual base, original row,
and observation. Since a_i<=P, 0<=N_p<=2M, but F_p is signed.

At zero-gray native starts with u_i=1 on its own anchor and zero
at the other, a_i is the Gaussian observation of that anchor's
mass. If both masses are positive then, writing pi=a_0/P,

    F_p=int P[pi^p+(1-pi)^p-1]>0                   (N2)

at every nondegenerate Gaussian covariance. Bounded initial anchor
separation and a fixed coarse covariance give a structural positive
lower bound at any fixed p. A positive initial gray reservoir is
not discarded: for general starts N2 is not the formula.

## 2. A nonpositive fine boundary, with no positive plateau residue

At a fixed exponent and a fixed classical stage, the unobserved
functional is exactly

    int[u_0^c+u_1^c-1]dmu<=-int D/H dmu<=0.        (N3)

There is also a useful uniform upper fine-face bound for varying p.
Let b_i=K(1_(u_i>0)mu), q_i=b_i/P. Then a_i<=b_i and
q_0+q_1<=1. Therefore

    R_0+R_1-P
      <=P[q_0^p+q_1^p-1]
      <=P min(q_0^p,q_1^p)
      <=P(q_0q_1)^(p/2).                          (N4)

If the two positive-support closures have fixed-stage separation
d_*>0, the ordinary Gaussian classification bound used in FPC
implies

    F_p<=C_0^p M exp[-c_0 p d_*^2/lambda_max(Gamma)].              (N5)

Thus limsup F_p<=0 whenever the covariance shrinks and
p/lambda_max(Gamma) tends to infinity. This is an upper bound for
a SIGNED functional; it does not require a rate for the negative
gray part. For fixed p, ordinary continuous-field observation
convergence also gives the exact limit N3.

The fixed-stage support separation is the actual GCP/DCC one.
No uniform separation in the native alpha limit is asserted.

## 3. The exact scalar source and favorable variation of p

For the i-th term the actual Euler derivatives are

    v_(i,*)=(1-p)R_i/P,       v_(i,i)=pR_i/a_i,
    phi_(i,i)=K^*v_(i,i).

The base contributions from the two terms are ADDED. The scalar
height-source loss is

    (kp C/H)int P^(1-p)a_i^(p-1)
                              K(u_i^(k-1)mu).

Conditional Jensen yields

    loss_i <=(c C/H) M^(1/c)
                              (int R_i)^(1-1/c).   (N6)

Indeed K(u^(k-1)mu)<=P^(1/k)a_i^(1-1/k), and
p-1/k=p(1-1/c). Since int R_i<=M, the total loss obeys

                         loss_0+loss_1<=2c C M/H. (N7)

No inverse observation scale and no singular Euler remainder occur
in this scalar bound. All receiving and covariance currents remain
separate.

At fixed mu,K,u_i, let pi_y=K(y-z)mu(dz)/P(y) and
m_i(k)=int u_i^k dpi_y. Then

    R_i=P m_i(c/p)^p,
    partial_p log R_i
       =-KL(u_i^(c/p)pi_y/m_i(c/p)||pi_y).          (N8)

Thus decreasing p while keeping k=c/p supplies the favorable
additional term

    -p' sum_i int R_i KL_i>=0.                    (N9)

This is the same exact conditional L^q mechanism as VPC35, now for
the signed sum N1. Subtracting the constant mass M does not change
the time or parameter derivative.

## 4. Exact untruncated finite-mark calibration

The complete power source for each term is the FPC product current
with its OWN two-slot Euler tests. To expose what an unconstrained
comparison does and does not give, temporarily drop only the
nonnegative paired-height reserve and the upper receiver constraint.

For a positive test phi, the scalar dual is

    s r^k-1-k(r-1)>=(k-1)[1-s^(-1/(k-1))].         (N10)

The convex perspective inequality under the same Gaussian kernel
transfers this lower bound to the corresponding output test:
the integral of T^(1+theta)T'^(-theta) dominates
(K^*T)^(1+theta)(K^*T')^(-theta), theta=1/(k-1).
There is no refitted receiving row.

For one oriented output displacement put

    d=log[(a_i'/a_i)/(P'/P)],       b=(1-p)/(k-1).

If the two actual observed coefficient arrays agree at this mark,
their completed current divided by their common coefficient is

    R_i{(1-p)[exp(p d)-1]
                -p(k-1)[exp(b d)-1]}.             (N11)

For k p=c>=1 one has b<=p. The function
t maps to [exp(t d)-1]/t is nondecreasing for t>0, for either
sign of d. Its coefficients have the same linear factor
p(1-p). Hence N11 is nonnegative, and is identically zero when
c=1. The paired statement follows by adding the reverse mark.

For unequal actual arrays A_*,A_i the exact formula retains A_*
on the first term and A_i on the second; no sign is asserted.
Even one common source row need not give A_*=A_i after the
different source weights are observed.

For a constant local diffusion the ordinary two-slot Fisher
coefficient is p(1-p)R_i. The unconstrained power completion
retains the fraction

    1-[k/(k-1)](1-p)=(kp-1)/(k-1)=(c-1)/(k-1).    (N12)

It vanishes at c=1 and is of order p for fixed c>1 as p decreases.
The backprojection Jensen reserve and the true upper cap remain
available; N12 is only the unconstrained calibration.

## 5. Why the gray boundary is useful, and what is still missing

Unlike a product entropy with positive fine face or a discarded
initial reservoir, N1 has a native positive coarse value and a
nonpositive fine boundary which retains the literal gray deficit.
Its scalar source is O(1/H), and its simultaneous p/k variation
has a favorable exact KL sign.

Those facts do NOT prove a current/copy comparison. The baseline
mass cannot be inserted into an existing relative clock as though
F_p were positive. The two actual conditional coefficient arrays,
the order-p reserve in N12, and the full constrained receiving
current remain to be controlled. A valid signed clock must preserve
both its gray boundary and any additional gray source or level
derivative; no abstract source-only closure is inferred.

Ancestry: FPC35, exact
`344dcc32223b4817dd9fc03417fe81426c4461f4`; VPC35,
`communication_variable_power_field_entropy_clock.md`, exact
`3f0a1192dfef109341957e59944a743e55322106`; PGC35, exact
`d51f6af0382a6a33828fdc439d07c9addbe04fd8`.
These complete sources were read. The new object here is the signed
SUM with the exact native gray fine boundary.

