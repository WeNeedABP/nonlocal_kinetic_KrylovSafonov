# Many-copy logarithmic spread also absorbs kinetic transport

Date: 2026-10-25. Author: `/root/signed_flux`.
Status: **complete pointwise auxiliary candidate, author checked; separate
review pending.** This extends MLS's velocity logarithm to a fixed block's
full kinetic configuration. It does not control changes of rank-selected
membership or prove a projected density estimate.

Dependency: the good-block idea from
`many_copy_log_spread_20261025.md`. The argument below is self-contained.

## MKL1 — Gauge and statement

Fix d>=1, 0<sigma<2 and ellipticity constants lambda,Lambda. For a fixed
block of N kinetic particles write centered positions and velocities as

    Y_i=X_i-Xbar,       U_i=V_i-Vbar,
    rho=|U|=(sum |U_i|^2)^(1/2),
    xi=|Y|=(sum |Y_i|^2)^(1/2),
    p=1+sigma,
    R=(epsilon^(2p)+rho^(2p)+xi^2)^(1/(2p)),
    Phi=log R,         epsilon>0.

Positions move with their actual velocities, and only one velocity block
jumps at a time. Block i has an even jump kernel K_i(w) between
lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma). Coefficients can depend
predictably on all particles and their past. No independence is used in
the pointwise statement. Let A be the sum of kinetic transport and these
single-block jump generators.

For a sufficiently large structural N, there is c>0 such that

    A Phi >= c lambda N R^(-sigma)                 (MKL1.1)

at every configuration. The size of N may depend on lambda itself as
well as Lambda/lambda: transport has unit coefficient. This is permitted
by the target's structural-constant convention.

## MKL2 — All but finitely many blocks have nonnegative increments

Let a_N=sqrt(1-1/N). A jump w in block i changes U by Pe_i w, where P
removes the average and |Pe_i w|=a_N|w|. If rho>0, call a block good if

    |U_i|^2<=a_N^2 rho^2/4.

Since sum |U_i|^2/(a_N^2 rho^2)=N/(N-1)<=2, fewer than eight blocks are
bad. If rho=0, every block is good.

Put z=rho^2, B=epsilon^(2p)+xi^2, and

    z_+=z+a_N^2|w|^2+2U_i dot w,
    z_-=z+a_N^2|w|^2-2U_i dot w.

For a good block, z_+ z_->=z^2. The function

    ell -> log(exp(p ell)+B)

is increasing and convex. Applying midpoint convexity at log z_+,log z_-
and then monotonicity proves

    Phi(U+Pe_iw)+Phi(U-Pe_iw)-2Phi(U)>=0.           (MKL2.1)

The zero cases follow by continuity, and rho=0 is immediate. Thus this
argument preserves the full good-block sign for the higher-power gauge;
it does not replace log(z^p+B) by the quadratic logarithm from MLS.

On the annulus 4R<=a_N|w|<=5R, for every block
|U+/-Pe_iw|>=a_N|w|-rho>=3R. Hence each increment of Phi is at least
log3 and the centered increment is at least2log3. Every good block gives

    L_i Phi>=lambda g (a_N/R)^sigma,
    g=|S^(d-1)| log3 integral_4^5 t^(-1-sigma)dt>0. (MKL2.2)

The factor one half in the even second-difference representation has
been included.

## MKL3 — Uniform negative cost for every bad block

Every block has the lower bound

    L_i Phi>=-Lambda b (a_N/R)^sigma,              (MKL3.1)

for a finite b depending only on d,sigma. Here is a direct three-range
proof. Regard B as fixed while differentiating in U. The gauge
(|U|^(2p)+B)^(1/(2p)) is one-Lipschitz, and the Hessian of its logarithm
has norm at most C_p/R^2. On a segment of length at most R/4, its gauge
stays at least3R/4. Therefore, for a_N|w|<=R/4, the negative centered
increment is bounded by C_p a_N^2|w|^2/R^2. Its stable radial integral
is bounded because sigma<2.

In the middle range R/4<=a_N|w|<=4R, write t=a_N|w|/R and b_0=rho/R,
so 0<=b_0<=1. The triangle inequality and R_new>=|U_new| give, for each
sign,

    Phi(U+/-Pe_iw)-Phi(U)>=log|t-b_0|.

Consequently the negative centered increment is at most
2[-log|t-b_0|]_+. Its integral against t^(-1-sigma) on [1/4,4] is
uniformly bounded for b_0 in [0,1]: the only possible singularity is a
translated integrable logarithm and the radial weight is bounded there.
For a_N|w|>=4R both increments are positive. Angular integration and
the even-kernel factor one half give MKL3.1.

It follows that

    sum_i L_i Phi
       >=[lambda g(N-8)-8Lambda b](a_N/R)^sigma.

Choose N large enough that the bracket is at least lambda g N/2.
Since a_N>=1/sqrt2,

    sum_i L_i Phi>=c_0 lambda N R^(-sigma),
    c_0=2^(-1-sigma/2)g.                           (MKL3.2)

## MKL4 — Transport costs only a structural multiple of R^(-sigma)

Centered transport gives Y_i'=U_i, while U is fixed in the transport
derivative. Thus

    T Phi=(Y dot U)/(p R^(2p)).

Because xi<=R^p and rho<=R,

    |T Phi|<=R^(1-p)/p=R^(-sigma)/p.              (MKL4.1)

Increase N further so that c_0 lambda N>=2/p. Combining MKL3.2 and
MKL4.1 proves MKL1.1, for example with c=c_0/2. The smoothness at rho=0
is sufficient: 2p>2 and epsilon>0 give a C2 velocity test. The spatial
part is quadratic and smooth. No singular |Y|^(2/(1+sigma)) derivative
has been used.

## MKL5 — Positive powers remove the logarithmic initial endpoint

For every 0<alpha<sigma, the convex jump-chain inequality gives

    L_i exp(alpha Phi)>=alpha exp(alpha Phi)L_i Phi.

Transport satisfies the ordinary exact chain rule. Hence

    A R^alpha>=c alpha lambda N R^(alpha-sigma).  (MKL5.1)

For any actual fixed-block law for which stopped Dynkin and the endpoint
alpha moments are justified, this yields

    c alpha lambda N E integral_0^tau R_t^(alpha-sigma)dt
       <=E R_tau^alpha-E R_0^alpha.               (MKL5.2)

The usual localization can instead retain a uniform endpoint bound and
pass by Fatou. In particular, coincident initial particles now have
finite initial storage epsilon^alpha, rather than log epsilon. For full
stable kernels the choice alpha<sigma is the needed large-jump
integrability; any claimed actual-law bound must retain its corresponding
endpoint moment. This note states the pointwise result and the precise
conditional Dynkin implication, not a separate process-existence theorem.

For kernels truncated at |w|<=J, the same collision proof works only when
5R<=a_N J. An application must stop or localize within that region and
retain the actual boundary/overshoot terms.

Finally, a block chosen by spatial rank has extra membership-change
terms, just as in MLS. MKL absorbs the continuous kinetic transport of
a fixed block's full configuration, but does not pay those rearrangements.
An inverse full-configuration spread estimate alone is not a projected
uniform-integrability theorem.
