# Near-level down-curvature capacity and a Cp logarithmic base clock

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **NLC37**.
Status: proved same-prior, covariance-averaged capacity reduction and
all-mark logarithmic base estimate. The remaining harmonic Gaussian
capacity, raw negative repair, and literal copy are not paid here.

## 1. Exact objective, law, and dependencies

Use the unweighted power objective of PHR37, exact
`c3e6befa130e3be442f415fcbaa1b2b8af151597`, with its independent
audit `b945ff9e446801fdfb5e8201d00b2f02d374c004`. Read SPS37,
`c6d482634d11c24cb5a14405c3d8d46a8c757583`, KHG37,
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`, and LFC37,
`7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`, in full. The
scaled-cap law is IPS37,
`c103119baed43cb1f5f2a570e81fc4090db1ed8b`. Its exact current
law and intrinsic floor are those already declared in PHR; the
following argument does not change the objective or select a row
separately for each observer realization.

Let `0<p<=1/2`, `k=c/p>=2`, and let `e>=0` be the intrinsic
posterior floor. For a positive Gaussian covariance Gamma set

    P=K mu, a_i=K(u_i^k mu), x_i=a_i/P,
    T_i=p(x_i+e)^(p-1), phi_i=K^*T_i,
    T_*=sum_i[(x_i+e)^p-e^p-p x_i(x_i+e)^(p-1)],
    phi_*=K^*T_*.

At a source with unique active feature `u=u_i>0`, define

    C_N(z)=u^k phi_(i,N)(z), C(z)=E_N C_N(z),
    pi(z)=k C(z)/(H u),
    B(z,w)=E_N delta_w^2 phi_*(z),
    A(z,w)=E_N delta_w^2[phi_*+sum_j u_j^k phi_j](z).       (N1)

Thus A is the FULL raw coefficient actually optimized, and pi is
its actual covariance-averaged material price. There is no swap of
optimization and observer averaging. The zero-C case has zero
price and is omitted from formulas containing a quotient.

## 2. A Gaussian harmonic lower bound before the average

Fix one covariance and let

    h=Gamma^(-1/2)Lw,
    m_N(z)=int K(y-z)T_i(y) Gamma^(-1/2)(y-z)dy / phi_i(z).

Gaussian exponential tilting and Jensen imply

    phi_i(z+/-Lw)/phi_i(z)
                  >=exp(+/-m_N.h-|h|^2/2).              (N2)

This uses only the sending tilted noise, not a source phase moment.
For nonnegative receiving features u_+,u_-, Holder's sharp two-term
power inequality gives

    u_+^k phi_i(z+Lw)+u_-^k phi_i(z-Lw)
       >=2 C_N exp(-b_N) [(u_++u_-)/(2u)]^k,
    b_N=|h|^2/2+(k-1)log cosh[(m_N.h)/(k-1)]
       <=|h|^2/2+(m_N.h)^2/[2(k-1)].                    (N3)

The inactive-color receivers in the full raw coefficient are
nonnegative. No receiving cap or tail is replaced by a sender.

Suppose now that the actual height curvature is negative. Write

    s=|delta_w^2 f_i|=H(u_++u_--2u)>0,
    x=pi s/(2C)=k s/(2Hu),
    B_G(z,w)=E_N[C_N b_N]/C.                            (N4)

The actual features and s are observer independent. Jensen in the
probability measure `C_N dP_N/C` gives the fully averaged inequality

    A >= B+2C{exp[k log(1+x/k)-B_G]-1}.                  (N5)

The same-prior tilted Gaussian moments in LFC make the displayed
weighted b_N finite on every positive-age stage. All calculations
can first be made on a common finite physical annulus. N5 itself
is pointwise in the physical mark and includes the true upper cap.

## 3. Near-level capacity: the base enters only logarithmically

Fix `0<theta<1` and restrict to sources `u>=theta`. The true cap
`u_++u_-<=2` implies `x/k<=1/u-1`. Consequently

    k log(1+x/k)>=u x>=theta x.                         (N6)

For any `0<=alpha<theta`, consider the actual averaged near-level
set

    L_alpha={d<0, u>=theta, A<=alpha pi s}.              (N7)

Using N5 and writing `b=B_-/(2C)` yields

    exp(theta x-B_G)<=1+alpha x+b,
    theta x<=B_G+log(1+b)+alpha x.

The second line uses
`log(1+b+alpha x)<=log(1+b)+alpha x`; it introduces no additive
constant. Therefore, on L_alpha,

    pi s <=[2C/(theta-alpha)]
                  [B_G+log(1+B_-/(2C))].               (N8)

For example, alpha=theta/2 gives coefficient `4C/theta`.
This bound controls the signed material capacity, not the magnitude
of a negative raw value A. A negative A may still have a repair cost.

The true cap also gives `pi s<=2k C(1-u)/u`. An everywhere finite
version of N8 that does not integrate a quadratic Gaussian tail is

    pi s <= 2C min{k(1-u)/u, B_G/(theta-alpha)}
             +[2C/(theta-alpha)]log(1+B_-/(2C)).         (N9)

Thus the remaining Gaussian term is explicitly truncated. It must
be compared with a genuine reserve or retained as an error; N9
does not assert that it is small.

## 4. The logarithmic base term has a full stable Cp bound

Let the mass of mu be M, put beta=sigma/2, and define

    K_2=E_N ||Gamma_N^(-1/2)L||_op^2.

On the active source set (and hence on any subset of it),

    C_tot=int C dmu
         =p E int P sum_i x_i(x_i+e)^(p-1)dy
         <=2pM.                                        (N10)

PHR's full passive-base estimate, followed by convexity of the
negative part under the observer average, gives for each mark

    int B_- dmu
       <=E int (delta_w^2 phi_*)_- dmu
       <=2p M K_2 |w|^2.                               (N11)

The homogeneous concave perspective
`F(C,b)=C log(1+b/(2C))` is increasing in both nonnegative
arguments. Its value at C=0 is interpreted by continuity. Jensen
for this perspective, N10, and N11 imply

    int C log(1+B_-/(2C))dmu
       <=C_tot log[1+(int B_-dmu)/(2C_tot)]
       <=2pM log(1+K_2 |w|^2/2).                        (N12)

The bounds N10--N12 apply before restricting to L_alpha; thus no
observer-dependent source set or conditional law is inserted.
For every `0<sigma<2`, the full stable radial integral of
`log(1+a|w|^2)` is finite and equals a structural constant times
`a^(sigma/2)`. Near zero it is quadratic; at infinity it grows only
logarithmically. Consequently

    int nu(dw)/2 int C log(1+B_-/(2C))dmu
                                      <=C_(d,sigma) p M K_2^beta.  (N13)

For example the unnormalized radial integral is
`int_0^infinity r^(-1-sigma)log(1+a r^2)dr
=pi a^beta/[sigma sin(pi beta)]`, by integration by parts.
This verifies every small and large mark, with no tail cutoff.

Under the exact IPS scaled-cap observer,

    K_2<=C/(p tau^(2/sigma)),
    right side of N13<=C p^(1-beta)M/tau.                (N14)

This is a genuine vanishing calendar clock. It improves the
untransformed PHR negative-base-part bound only in the specific
logarithmic expression N8. It does not turn the full raw negative
part into a Cp quantity.

## 5. Exact headroom interface and limitations

For any reference excess `0<=r_0<=Q_ref`, split its negative
curvature price by N7. On the complementary high-raw portion,
`A>alpha pi s`, and therefore

    int_(d<0,u>=theta) pi r_0 s dm
       <=Q_ref int_(L_alpha)pi s dm
                         +(Q_ref/alpha)int_(d<0) A_+dm. (N15)

Here alpha must be positive. KHG's separately allocated extra-box
gain `B_extra int_(d<0) A_+dm` can pay the last term if
`B_extra>=Q_ref/alpha`; this box is fixed before constructing
the actual law. The remaining material capacity is bounded by
N9, and its logarithmic base portion is paid by N13. The extra
gain spent in N15 cannot also be spent on PHR's colored receiver
credit or any other comparison.

This is not yet a complete selected-current estimate. The original
reference raw base current, negative raw repair values, source
slack, constant joint floor, and literal optimized copy retain
their exact signs and allocations. In particular, N8 does not pay
`Q_ref A_-`, and the truncated harmonic Gaussian term in N9 is
not an O(p) error just because its small-mark expansion is
quadratic. A full proof must combine these remaining terms on
the same actual optimized law.
