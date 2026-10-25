# Exact transpose balance gives a uniform sector bound and cutoff energy

Date: 2026-10-25. Author: `/root/radial_physical_entropy`.
Status: complete auxiliary candidate; author checked, separate review requested.
The exact target does not assume transpose balance. This is a proper subclass
mechanism, not a proof for arbitrary target kernels.

## BSC1. Hypotheses and statements

Fix d>=1 and 0<sigma<2. Write

    L f(v)=PV integral (f(v+w)-f(v))k(v,w)|w|^(-d-sigma)dw,
    k(v,w)=k(v,-w),       0<=k<=Lambda.

Assume exact distributional transpose balance:

    integral L phi(v)dv=0 for every phi in C_c^infinity(R^d).   (BSC1.1)

For smooth compactly supported f,g define E(f,g)=-integral (L f)g.
Then

    |E(f,g)|<=C(d,sigma)Lambda
                        ||f||_(dot H^(sigma/2))||g||_(dot H^(sigma/2)).
                                                               (BSC1.2)

Consequently E extends uniquely and continuously to the homogeneous energy
space. For inhomogeneous H^(sigma/2) it has the corresponding immediate
bound. No derivative or radial regularity of k appears. If also k>=lambda>0,

    E(f,f)=(1/2)integral integral (f(v+w)-f(v))^2 K(v,w)dw dv
                     >=c(d,sigma)lambda ||f||_(dot H^(sigma/2))^2. (BSC1.3)

Here K(v,w)=k(v,w)|w|^(-d-sigma). Time and position may be arbitrary
measurable parameters; the constants are pointwise uniform in those parameters.

There is also a cutoff estimate. For 0<=eta<=1 in C_c^2(R^d), put

    W_eta(v)=|eta(v)L eta(v)|
          +Lambda integral (eta(v+w)-eta(v))^2 |w|^(-d-sigma)dw.

For bounded smooth u (or by the approximation described below),

    E(u,u eta^2)>= (1/4)integral integral
                          |u(v+w)eta(v+w)-u(v)eta(v)|^2 K(v,w)dw dv
                       -C integral u(v)^2 W_eta(v)dv.          (BSC1.4)

The number 1/4 can be reduced without consequence. The tail of W_eta is
integrable, and its size is controlled by Lambda and the fixed cutoff's C2
norm and support. A bounded classical subsolution can therefore be tested
against its positive level truncation times eta^2 with structural constants.

## BSC2. Exact balance identity

The jump product identity gives

    L(fg)=f Lg+g Lf+Gamma_K(f,g),
    Gamma_K(f,g)(v)=integral [f(v+w)-f(v)][g(v+w)-g(v)]K(v,w)dw.

The cross integral is absolutely convergent for smooth functions. Integrating
and using BSC1.1 yields

    E(f,g)+E(g,f)=integral Gamma_K(f,g).                       (BSC2.1)

This proves BSC1.3 immediately. It uses transpose balance, not pair symmetry.
For Schwartz functions the same identity follows by compact cutoff and
the stable upper bound: both L(fg) and the cross integral are integrable.

## BSC3. Dyadic proof of the sector bound

Use smooth homogeneous Littlewood--Paley projectors Delta_j, j in Z, with
Fourier support at frequencies comparable to 2^j. The elementary translation
estimates for f_j=Delta_j f are

    ||delta_w^2 f_j||_2<=C min(2^(2j)|w|^2,1)||f_j||_2,
    ||f_j(.+w)-f_j||_2<=C min(2^j|w|,1)||f_j||_2.

They follow from the Fourier multipliers of translations and Plancherel.
Increment evenness and Minkowski give

    ||L f_j||_2<=C Lambda 2^(sigma j)||f_j||_2.                (BSC3.1)

In particular, if j<=k,

    |E(f_j,g_k)|<=C Lambda 2^(sigma(j+k)/2)
                       2^(-sigma(k-j)/2)||f_j||_2||g_k||_2.   (BSC3.2)

For j>=k write m=j-k. The mixed increment energy is bounded by Lambda
times ||f_j||_2||g_k||_2 times

    C integral_0^infinity min(2^j r,1)min(2^k r,1)r^(-1-sigma)dr.

Splitting at 2^(-j) and 2^(-k) evaluates this bound as

    C 2^(sigma k),                            sigma<1;
    C (1+m)2^k,                               sigma=1;
    C 2^((sigma-1)j+k),                        sigma>1.       (BSC3.3)

Normalize by 2^(sigma(j+k)/2). These quantities decay respectively as
2^(-sigma m/2), (1+m)2^(-m/2), and 2^(-(1-sigma/2)m).
Now use BSC2.1 to exchange the high-frequency input and low-frequency test:

    E(f_j,g_k)=integral Gamma_K(f_j,g_k)-E(g_k,f_j).

The second term obeys BSC3.2, and the first obeys BSC3.3. Thus, with
a=min(sigma/2,1-sigma/2)>0, every j,k satisfy

    |E(f_j,g_k)|<=C Lambda 2^(sigma(j+k)/2)
                 (1+|j-k|)2^(-a|j-k|)||f_j||_2||g_k||_2.    (BSC3.4)

The discrete kernel (1+|m|)2^(-a|m|) is summable. Cauchy--Schwarz and
the discrete convolution inequality therefore yield BSC1.2, using
sum_j 2^(sigma j)||Delta_j f||_2^2 comparable to ||f||_(dot H^(sigma/2))^2.

All summations may first be finite. For Schwartz f, the bound BSC3.1 and
rapid high-frequency decay show L sum_(|j|<=J)Delta_j f ->L f in L2;
the low-frequency tail tends to zero by its geometric 2^(sigma j) factor.
The test partial sums converge in L2. Hence the finite sums converge to the
original bilinear form. Density then supplies its continuous extension.
No regularity of the coefficient in the base variable is used in this passage.

## BSC4. A direct localized energy identity avoids adjoint-cutoff drift

For smooth u, direct expansion gives

    E(u,u eta^2)-E(u eta,u eta)
       =integral u^2 eta L eta
        +integral integral u(v)eta(v)[u(v+w)-u(v)]
                                      [eta(v+w)-eta(v)]K(v,w)dw dv.
                                                               (BSC4.1)

The first term uses L eta, whose small jumps cancel by increment evenness.
It does NOT contain the potentially large adjoint L^* eta.
The second integral is absolutely convergent. Put

    A=integral integral eta(v)^2|u(v+w)-u(v)|^2 K,
    R=integral integral u(v)^2|eta(v+w)-eta(v)|^2 K.

Young's inequality bounds the absolute value of the cross term by
delta A+(4delta)^(-1)R. Also

    A<=2 integral Gamma_K(u eta,u eta)+2R',
    R'=integral integral u(v+w)^2|eta(v+w)-eta(v)|^2 K(v,w)dw dv.

Both R and R' are at most Lambda times
integral u(v)^2 integral |eta(v+w)-eta(v)|^2|w|^(-d-sigma)dw dv;
for R' change v+w to v and use the pointwise upper bound. By balance,
E(u eta,u eta)=(1/2)integral Gamma_K(u eta,u eta). Choose, for example,
delta=1/16 in BSC4.1 and lower the positive constant to 1/4. This proves
BSC1.4.

The weight W_eta is controlled as follows. Evenness gives

    ||L eta||_infinity<=C Lambda (||D^2 eta||_infinity+||eta||_infinity).

The same bound applies to the local part of the square-increment integral.
Outside twice a ball containing supp eta, its square-increment integral is
at most C_eta |v|^(-d-sigma). Thus W_eta is integrable and costs bounded
exterior velocity values, not exterior derivatives.

For a level k let u=(f-k)_+ and a=f-u=min(f,k). At every source point
where u>0, one has a=k and a(v+w)-a(v)<=0. Hence

    E(f,u eta^2)>=E(u,u eta^2).                              (BSC4.2)

This inequality first holds for regularized truncations and finite jump
cutoffs, or directly when all terms are classically integrable. Approximate
the convex truncation, use local Lipschitz regularity of classical f and
sigma<2 for its square increments, then use Fatou for the positive energy
and stable tail domination for bounded exterior values. This gives the
stated local truncation estimate in the classical domain used by the repo.

For a kinetic subsolution T f<=L f+h, multiply by u eta^2 chi(t,x)^2,
where chi is a compact time/space cutoff. The usual scalar chain rule gives

    (1/2)partial_t integral chi^2 eta^2 u^2
       +c integral chi^2 Gamma_K(u eta,u eta)
      <=C integral chi^2 u^2 W_eta
        +integral eta^2 u^2 |chi T chi|
        +integral h u eta^2 chi^2.                           (BSC4.3)

Here all non-time integrals include x and v, and the transport cutoff is
supported where eta is compact in v. The initial energy is retained on
integrating time, or removed by choosing a cutoff vanishing at the earlier
endpoint. This is an energy estimate, not yet a complete oscillation lemma.

## BSC5. Relation to the primary nonlocal kinetic theorem

The primary source inspected is Imbert--Silvestre, arXiv:1608.07571v3
(21 February 2019), Theorem 1.5 and Sections 4--6:
https://arxiv.org/pdf/1608.07571

Its theorem assumes additional antisymmetric first-moment cancellation when
sigma=2s>=1. Exact transpose balance does not supply that hypothesis.
Theorem 4.1 there is a sector estimate; BSC3 proves the needed form estimate
under the different hypotheses of increment evenness and exact balance.
BSC4 similarly pays cutoff energy using L eta rather than an uncontrolled
adjoint drift. These observations do not by themselves verify every later
use of the source's cancellation hypothesis. A full proof substitution for
sigma>=1 is therefore explicitly still CONDITIONAL.

The distinction is real. Use one of ARI's balanced shells
b(v,w)=a0+epsilon cos(nv)q(nw). Its first antisymmetric moment over any
fixed ball containing the shell is

    integral w[K(v,v+w)-K(v+w,v)]dw
       =epsilon n^(sigma-1)sin(nv)J_q,
    J_q=integral r sin r q(r)|r|^(-1-sigma)dr>0.               (BSC5.1)

The outgoing first moment is zero by evenness; expand cos(n(v+w)) for
the incoming one. Positivity of J_q follows because r sin r/(1-cos r)
=r cot(r/2) strictly decreases on [1,2], while q is positive on the inner
subannulus, negative on the outer one, and balanced against (1-cos r).
For sigma>1 this grows without bound as n increases. At sigma=1, use
n_j=M4^j and v=2pi/(3M): all sin(n_jv)=sqrt(3)/2, so the sum grows
linearly in the shell count. Choose M large enough that this v lies in a
fixed interior velocity ball and all shells lie in the fixed integration ball.
Thus the source's first-moment condition is not silently automatic here.

For sigma<1 that additional source condition is absent. A separate note
`balanced_subcritical_holder_20261025c.md` checks a direct theorem application
with the exact balance/PV and extension hypotheses stated there.

## BSC6. Outgoing smooth-source and cutoff commutator estimates, all sigma

These two estimates require increment evenness and the stable upper bound,
but not transpose balance. Balance is needed separately for BSC3 and BSC4.
For every bounded C2 function phi,

    ||L phi||_infinity<=C(d,sigma)Lambda ||phi||_(C_b^2).

This follows by replacing the integrand by half its symmetric second
difference for |w|<=1, and using the boundedness of phi for |w|>1.
Consequently, for g in L1 for which the form is defined,

    |E(phi,g)|<=C Lambda ||phi||_(C_b^2)||g||_1.              (BSC6.1)

In particular, the right side of the primary source's Lemma 4.9 is available
without an antisymmetric first-moment hypothesis: the nonnegative terms
involving epsilon can simply be added to BSC6.1. No estimate of L^* phi
is asserted.

Here is a local commutator estimate suitable for the source's Lemma 4.11.
Let D be compact, Omega open, D compactly contained in Omega, and
phi in C_c^2 with support in D. Put

    delta=dist(D,R^d\Omega)>0, r=delta/2, E=D+B_r.

For f in H^(sigma/2)(Omega) intersect L-infinity(R^d), the combined distribution

    C_phi f=L(phi f)-phi Lf

has the decomposition h1+h2, where h2 vanishes outside E and

    |h1(v)|<=C Lambda ||phi||_infinity ||f||_infinity
                             (r+dist(v,D))^(-sigma),
    ||h1||_(L2(R^d\Omega))
          <=C Lambda ||phi||_infinity r^(-sigma)||f||_(L2(D)),
    ||h2||_2<=C Lambda ||phi||_(C_b^2)||f||_(H^(sigma/2)(Omega)).
                                                               (BSC6.2)

The constant in the last estimate can be taken independent of r; it is
enough to integrate the square cutoff increments over all w. If Omega=R^d,
take h1=0 and apply the following global product identity directly.

For smooth f the exact identity is

    C_phi f=f Lphi+Gamma_K(f,phi).                            (BSC6.3)

For the local version define

    h1(v)=integral_(|w|>=r) f(v+w)[phi(v+w)-phi(v)]K(v,w)dw,
    h2(v)=f(v)L_(<r)phi(v)
          +integral_(|w|<r)[f(v+w)-f(v)]
                            [phi(v+w)-phi(v)]K(v,w)dw.

Their sum is BSC6.3. The support claim follows because a nonzero cutoff
increment with |w|<r requires v in E. All source and receiver velocities
appearing in h2 then lie in Omega. The truncated outgoing operator obeys
||L_(<r)phi||_infinity<=C Lambda ||phi||_(C_b^2), again by evenness.
Cauchy--Schwarz gives

    || integral_(|w|<r) delta_w f delta_w phi K dw ||_2^2
       <=[sup_v integral (delta_w phi)^2 K dw]
                           integral_(Omega x Omega) |f(v')-f(v)|^2 K dv'dv
       <=C Lambda^2 ||phi||_(C_b^2)^2
                              [f]_(H^(sigma/2)(Omega))^2.

This proves the last estimate. The first estimate follows by the outgoing
tail bound, since |w|>=r and, when v is outside D, a nonzero integrand also
requires v+w in D. For v outside Omega, phi(v)=0, and Schur's inequality
applied to the kernel 1_(v outside Omega)1_(v' in D)K(v,v'-v) proves the
second estimate; both its row and column integrals are <=C Lambda r^(-sigma)
by the pointwise stable upper bound.

Without balance, this notation denotes the distributional limit of the
combined commutator expressions for smooth approximations, using their
cancellation. It does not separately assert that Lf or L(phi f) is defined
on H^(sigma/2) for arbitrary measurable base coefficients. Under BSC1.1,
the sector theorem defines those separate operators in H^(-sigma/2), so
the notation is their ordinary distributional difference.

For rough f in the stated space, use local H^(sigma/2) approximation on an
open neighborhood of E and retain f outside that neighborhood. The h2
estimate gives L2 convergence locally, and the far integral is absolutely
defined and converges distributionally by dominated convergence (or local
L2 convergence and the Schur bound). This defines the commutator and gives
BSC6.2. Thus the primary source's high-order commutator decomposition can
be used with its fractional-source term h3 identically zero. For sigma<1,
the source's stronger L2-only local estimate follows directly by the same
Schur argument with |delta_w phi|K, whose near-row and column integrals are
finite; no H^(sigma/2) norm is then needed.

The explicit uses of the source's Lemma 4.7 found in Section 4 are its
Lemma 4.9 and the antisymmetric part of Lemma 4.11. BSC6.1 and BSC6.2
replace those conclusions without claiming Lemma 4.7 itself. A complete
later proof-dependency check is recorded separately before any all-order
Holder conclusion is asserted.
