# Translating-periodic marginals cannot repair the Hencl example into martingales

Date: 2026-10-28. Author: /root/coupling; /root supplied the spatial-L2
conditional-Jensen strengthening in TPM1.0.
Status: complete auxiliary argument; independent audit requested.
This is a marginal obstruction to a proposed repair of HTC/HBP. It does
not assume the new path laws use the deterministic quantile paths. It
does not address arbitrary nonperiodic actual stable laws.

## TPM1. A general translating-periodic martingale criterion

Let I=[a,b] have length strictly greater than 2L, where L>0. Suppose a
adapted continuous position X and an integrable martingale V, on the same
filtration, satisfy

    X_t-X_s=integral_s^t V_r dr,      s,t in I.

Assume sup_(t in I) E|X_t|^2<infinity and, for some real c, suppose that
the spatial marginals satisfy

    Law(X_(t+L))=Law(X_t+cL),        a<=t<=b-L.             (TPM1.1)

Then V_t=c for dt times probability almost every point, and

    X_t=X_a+c(t-a),                 t in I, almost surely. (TPM1.2)

No Markov property, fixed velocity coefficient, independence, or particular
jump structure is required. Integrable martingale means a true martingale
on the whole interval, not only a compensated local martingale after
truncating its large jumps. Finite expected BV alone does not imply it.

Proof. The martingale property and conditional Fubini imply, for t+h<=b,

    h V_t=E[X_(t+h)-X_t | F_t].

Conditional Jensen therefore gives

    E|V_t|^2<=h^(-2) E|X_(t+h)-X_t|^2<infinity.       (TPM1.0)

Conditional Fubini is legitimate before this L2 conclusion: E|V_r|<=
E|V_b| throughout I, so its time integral is finite. On every compact
subinterval of [a,b), (TPM1.0) with a fixed h supplies a uniform L2 bound.
Thus V is an L2 martingale on every such subinterval.

Since E V_t is constant, m(t)=E X_t is affine. Comparing m(t+L) and m(t)
in (TPM1.1) gives E V_t=c. Put Y_t=X_t-ct and U_t=V_t-c. On each compact
interior time interval, Y_t=Y_s+integral_s^t U_r dr and the martingale
property give

    E[Y_t U_t]-E[Y_s U_s]=integral_s^t E[U_r^2]dr.

Indeed E[Y_s U_t]=E[Y_s U_s] and E[U_r U_t]=E[U_r^2] for r<=t;
the local uniform L2 bounds justify Fubini. This proof needs neither a
fourth-moment bound nor an unverified stochastic-integral expectation.
Also

    g(t):=E[Y_t^2],       g'(t)=2E[Y_t U_t]

in the absolutely continuous/distributional sense. Consequently

    g''(t)=2E[U_t^2]>=0                               (TPM1.3)

as distributions on the interior of I. In particular g is convex.
Equation (TPM1.1) makes g L-periodic wherever both times lie in I.
For every u with [u,u+2L] strictly inside I, the three values
g(u),g(u+L),g(u+2L) are equal. Equality in the midpoint inequality of a
convex function forces it to be constant on that interval. Since |I|>2L,
such intervals cover its interior and overlap, so g is constant there.
Equation (TPM1.3) yields E[U_t^2]=0 for almost every t. Fubini, the
integral relation for X, and continuity at the endpoints prove (TPM1.2).
The terminal value of V is immaterial to the asserted dt statement.

## TPM2. The exact periodicity of the tiled HTC marginals

HTC extends a boundary-fixed unit-square homeomorphism by integer tiling.
Writing its components as H_0,H_1, this gives, for all integers n,m,

    H_0(u+n,v+m)=H_0(u,v)+n,
    H_1(u+n,v+m)=H_1(u,v)+m.

The CDFs are G_0(t,x)=Psi(H_0(x-t,x+t)) and
G_1(t,x)=Psi(H_1(x-t,x+t)). Therefore, exactly at every time,

    G_0(t+1,x+1)=G_0(t,x),
    G_1(t+1,x-1)=G_1(t,x).                           (TPM2.1)

Equivalently their marginal probabilities obey

    mu_0(t+1)=translate(+1)_# mu_0(t),
    mu_1(t+1)=translate(-1)_# mu_1(t).               (TPM2.2)

The HBP packing refinement preserves tiling and all these identities.
The interval [-T_0,T_0] in HTC can and does have T_0>1, with its endpoint
supports strictly oppositely ordered as in HTC6.

## TPM3. No pair of alternative integrable-martingale velocity superpositions

Suppose BOTH marginal families mu_i admitted some path laws with
integrable martingale velocities and X'=V on [-T_0,T_0]. These
need not be the original quantile laws and may have arbitrary additional
randomness or a different filtration. TPM1 applied separately gives

    X^0_t=A+t,             X^1_t=B-t

for random intercepts A,B. The existence of ordinary spacetime occupation
densities implies that the laws of A and B have ordinary probability
densities r_0,r_1: choose one nonexceptional time slice and translate it.
Thus rho_0(t,x)=r_0(x-t), rho_1(t,x)=r_1(x+t).

The strict opposite support order at the endpoints means that every
pair of supported intercepts satisfies

    -T_0 < (B-A)/2 < T_0.

Tonelli and the linear substitution a=x-t, b=x+t, whose absolute
Jacobian is two, consequently give

    integral_(-T_0)^T_0 integral_R rho_0(t,x)rho_1(t,x)dx dt
       =(1/2) integral_R integral_R r_0(a)r_1(b)da db
       =1/2.                                           (TPM3.1)

This contradicts HTC's rho_0 rho_1=0 almost everywhere. No L2 density
bound was used; the product becomes integrable only after this two-variable
substitution. Hence at least one of the two HTC marginal families has
NO integrable martingale-velocity superposition over this interval.

## TPM4. Gaussian full-support profiles give the same obstruction

The positive rank profile in HFS may instead be the standard Gaussian

    eta_G(R)=(2pi)^(-1/2) exp(-R^2/2).

All its required profile properties persist: it is positive and bounded,
sum_m sup_[m,m+1] eta_G<infinity, and the bounded displacement of H gives
Gaussian upper decay for eta_G(F_i(t,x)) on a fixed time strip. Thus HFS's
global Lp occupations and HBP's expected BV estimate remain valid. The
random uncut rank R is Gaussian, while

    |X^0_t-(R+t)|<=C,       |X^1_t-(R-t)|<=C.

Consequently all spatial moments are finite uniformly on compact time
intervals. These modified marginals retain full spatial support and
the exact translating periodicity (TPM2.2).

If both Gaussian-profile marginal families admitted integrable martingale
velocities on a time interval of length greater than two, TPM1 would again
force rigid translation at velocities +1 and -1. Write the resulting
intercept densities as r_0,r_1. They are ordinary L1 probabilities with
full support, because the spatial marginals have those properties.

For every nonempty open time interval J, choose bounded open intercept
intervals A,B such that (b-a)/2 belongs to J for all a in A,b in B.
Full support gives integral_A r_0>0 and integral_B r_1>0. The same change
of variables as above shows

    integral_J integral_R r_0(x-t)r_1(x+t)dx dt
       >=(1/2)(integral_A r_0)(integral_B r_1)>0.

This contradicts segregation. Thus the full-spatial-support diagnostic
with Gaussian ranks also cannot be repaired by choosing different
integrable martingale path laws for its same marginals.

## TPM5. Exact significance and limitations

HBP removes the lack of a cadlag velocity version and gives finite
expected total variation, but changing only the path representation
cannot add integrable martingale velocity to BOTH of its fixed
spatial marginal families. The obstruction is in the marginal evolution,
not merely the fact that the displayed quantile paths reveal their future
from the initial rank.

This is not a theorem about arbitrary L1 segregated actual stable laws.
Their spatial marginals need not be translating-periodic or have finite
second moments. Full stable velocities of order sigma<=1 need not be
integrable true martingales, and the conditional-mean argument cannot be
asserted for them without a separate justification. Killing or conditioning
can also change the martingale identity. A new counterexample retaining
actual stable production would
have to change those essential features, rather than simply superpose
new velocities over the existing HTC/HBP marginals.

Inputs inspected: HTC source 74f96d1165ada4c328b1a3a56380c77d5e8ce458;
HBP source 3c1a61d4d852c539b1eeaa0700f1a0183a00d138; HFS source
5ef110d4bb159bc99b9436a1fe353ee1ccac2c43; Gaussian-profile source
cc5345b40e9ad2024ef9c2aa438ee3f5a02d53ab. The martingale and convexity
argument is proved directly above.
