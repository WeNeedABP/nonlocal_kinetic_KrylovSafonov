# Sparse spatial frequency words give actual Euclidean L2 occupation

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law theorem, author reconstructed;
independent audit requested. It covers the fixed sufficiently large
geometric cosine cascade, including arbitrary deterministic anchors.
No initial Haar law, phase density, or product ansatz is assumed.

Exact sources read and used:

* CFU, `trace_cosine_shell_fourier_uniqueness.md`,
  `316e2ecae8f709b4aeb392beafb5d2961febe594`: exact signed
  killed-frequency representation and actual-law approximation.
* GFD, `../2026-10-28-continuation/general_closure_spacetime_fourier_decay.md`,
  `efcc403996c11ec64ed7254e4ba93ea088fe686f`, especially GFD4:
  the nonnegative averaged characteristic power bound for any actual
  stable kinetic law. That estimate is uniform in the initial law
  and requires no velocity moment. This note imports its PTC premise
  at the source's exact scope; it does not re-audit the upstream
  velocity-concentration theorem.

The new proof pays ALL repeated shifts and balanced-base carries.
It uses a small part of the free damping to control any spatial
frequency left over after the shifts. That payment is what removes
the special Haar-start restriction of the simpler digit-count idea.

## SSL1. Statement

Fix d=1, 0<sigma<2, a0>epsilon>0, and disjoint radial annuli E_j.
Consider the cosine coefficient and its well-posed actual law from CFU,

    k(t,x,v,w)=a0+epsilon sum_(j>=1)
                            cos(B^j x+m_j(t)v)1_(E_j)(w),

with the fixed stable bounds of that source. For the PTD/FGC example
take E_j={M_j^(-1)<|w|<2M_j^(-1)}, M_j=B^(j/(1+sigma)),
and its sawtooth clocks. The argument below uses only the displayed
spatial frequencies, disjointness of the mark channels, and the CFU
representation. The negative sign of all cosine amplitudes is covered
by the same absolute representation.

There exists a sufficiently large finite ODD integer B, depending
only on the stable parameters and epsilon/a0, such that for every
closed interval J=[a,b] contained in (0,T), and EVERY initial phase
probability, the actual spatial occupation has a real density with

    int_J int_R rho(t,x)^2 dx dt<=C_(a,b,T).            (SSL1.1)

The constant is uniform over all finite heads of this same class,
over their clock reset phases, and over the initial probability.
It need not be a uniform bound at individual times. In particular it
is compatible with purely singular spatial endpoints at prescribed
dense sets of times.

For the raw PTD clocks, whose finite heads converge to their unique
infinite law, the spatial occupation densities converge strongly in
L2(J times R). For a fixed tight initial family they also converge in
L1(J times R). The proof of this compactness is included below.

## SSL2. Balanced digits are the exact shift word metric

Write h=(B-1)/2. Every integer k has a finite balanced expansion

    k=sum_(l>=0) d_l B^l,       -h<=d_l<=h.

Put ell_B(k)=sum_l |d_l|. This is the MINIMUM number of signed shifts
by powers 1,B,B^2,... whose sum is k; repeated shifts and cancellation
are allowed in this minimum.

Here is a direct carry proof. In any finite integer-coefficient
representation, replace a coefficient c by its balanced residue d
and carry q=(c-d)/B to the next coefficient. Its coefficient l1 norm
changes by at most |d|+|q|-|c|. For q nonzero,

    |c|=|Bq+d|>=B|q|-|d|>=|q|+|d|,

because 2|d|<=B-1<=(B-1)|q|. For q=0 there is no change. Thus
normalizing successive digits never increases the l1 cost and gives
the finite balanced expansion. Conversely that expansion is a word
of exactly ell_B(k) signed shifts. This proves the assertion.

Let

    A_r={B k: k integer and ell_B(k)<=r},
    d_r(xi)=dist(xi,A_r),                              (SSL2.1)

for real xi and nonnegative integers r. A dual path with r genuine
shifts has EVERY intermediate spatial frequency at distance at
least d_r(xi) from zero, because any prefix uses at most r shifts.
This includes words using arbitrarily high powers that later cancel.

## SSL3. Free damping pays a large residual spatial frequency

Put q=epsilon/a0<1. On the backward frequency process the total
event hazard is a0 c_sigma |eta|^sigma, accepted shifts have rates
epsilon ell_j(eta)/2 for each sign, and the remaining hazard kills.
At an elapsed time L the absolute characteristic payoff is bounded
by the survival probability, for ANY initial physical probability.

Consider a word with exactly r accepted shifts and survival to L.
Let Delta_0,...,Delta_r be its free flight lengths, summing to L.
On a segment with spatial frequency xi_l,

    int_0^Delta |eta_l+u xi_l|^sigma du
           >=|xi_l|^sigma Delta^(1+sigma)/[2^sigma(1+sigma)].

Indeed the minimum over eta_l is attained when the affine function
has its zero at the midpoint, and direct integration gives that
value. Using SSL2.1 and convexity of t^(1+sigma), the full free
damping exponent A satisfies

    A>=c_* d_r(xi)^sigma L^(1+sigma)/(r+1)^sigma,
    c_*=a0 c_sigma/[2^sigma(1+sigma)].                 (SSL3.1)

Choose once

    vartheta=(1-q)/2,
    qbar=q/(1-vartheta)=2q/(1+q)<1.

Split e^(-A)=e^(-(1-vartheta)A)e^(-vartheta A).
The first factor, with the ORIGINAL accepted-shift intensities,
is exactly the event density of another valid killed frequency
process whose total hazard is (1-vartheta)a0 c_sigma |eta|^sigma.
It remains above the total accepted intensity. Its conditional
accepted probability at each event is at most qbar, so the total
weight of words with exactly r accepted shifts and survival is at
most qbar^r.

For L>=a>0, spending the second factor with SSL3.1 therefore proves

    |hat mu_L(xi,0)|
       <=sum_(r>=0) qbar^r
            exp[-c_a d_r(xi)^sigma/(r+1)^sigma].       (SSL3.2)

The initial characteristic has modulus at most one, so no spatial
Haar orthogonality or velocity regularity is hidden here. The same
estimate holds uniformly for finite heads: their accessible prefix
sets are subsets of A_r. The argument can first be made for those
heads and then passed through CFU, or read directly from its exact
infinite killed-word representation.

## SSL4. A summable convolution envelope for every real frequency

The nearest-point distance in SSL3.2 obeys

    exp[-c_a d_r(xi)^sigma/(r+1)^sigma]
       <=sum_(m in A_r)
                       exp[-c_a |xi-m|^sigma/(r+1)^sigma].

All terms are nonnegative, so Tonelli gives

    |hat mu_L(xi,0)|
       <=sum_(m in B Z) sum_(r>=ell_B(m/B))
             qbar^r exp[-c_a |xi-m|^sigma/(r+1)^sigma].

Let r0=sqrt(qbar), which is strictly less than one. Split qbar^r
into r0^r r0^r and bound the first factor by r0^(ell_B(m/B)).
There are constants C_a,c_a'>0 such that, for every u>=0,

    sum_(r>=0) r0^r exp[-c_a u^sigma/(r+1)^sigma]
             <=C_a exp[-c_a' u^(sigma/(1+sigma))].      (SSL4.1)

One elementary proof splits at r+1=u^(sigma/(1+sigma)). Above this
threshold the geometric tail gives the stated exponential; below it
the second exponential is at most exp[-c u^(sigma/(1+sigma))], while
the geometric factors have bounded sum. Small u is absorbed into C_a.

Consequently, uniformly for all L in [a,T],

    |hat mu_L(xi,0)|<=G_a(xi),
    G_a(xi)=C_a sum_(m in B Z) r0^(ell_B(m/B))
                  exp[-c_a' |xi-m|^(sigma/(1+sigma))].  (SSL4.2)

This is an envelope on the FULL real frequency line. In particular,
an arbitrary initial anchor is covered. Its characteristic was never
replaced by the Kronecker delta available for Haar position starts.

## SSL5. GFD makes the sparse envelope square-integrable in spacetime

Write f(t,xi)=E exp(i xi X_t). Choose a smooth nonnegative g equal
to one on J and compactly supported in a slightly larger positive
time interval. GFD4 supplies a structural gamma>0 and

    int_J |f(t,xi)|^2 dt<=C_J (1+|xi|)^(-gamma),       (SSL5.1)

with the harmless small-frequency adjustment shown. On the other
hand SSL4.2 bounds the same integral by |J| G_a(xi)^2.
The geometric mean of these two bounds is

    int_J |f(t,xi)|^2 dt
            <=C_J (1+|xi|)^(-gamma/2) G_a(xi).         (SSL5.2)

The right side is integrable if B is sufficiently large. To check
this without losing the carries, integrate each translated stretched
exponential in SSL4.2. Its polynomial moments are finite, and

    int_R (1+|xi|)^(-gamma/2)
                     exp[-c|xi-m|^(sigma/(1+sigma))] dxi
                           <=C (1+|m|)^(-gamma/2).

The needed sum is therefore

    sum_(k in Z) r0^(ell_B(k)) (1+B|k|)^(-gamma/2).    (SSL5.3)

If k has highest nonzero balanced digit j, then |k|>=B^j/2, and
the sum of r0^(ell_B(k)) over exactly that digit level is

    [S_B(r0)-1] S_B(r0)^j,
    S_B(r0)=sum_(d=-h)^h r0^|d|
                              <=(1+r0)/(1-r0).

Thus SSL5.3 is finite whenever

    B^(gamma/2)>S_B(r0).                              (SSL5.4)

One may choose a fixed odd B satisfying the stronger explicit
inequality B^(gamma/2)>(1+r0)/(1-r0). All parameters in this choice
are structural. It is compatible with making B still larger for
FGC/PTD's smooth-test comparison and the existing row-window class.

Tonelli in (t,xi) and Plancherel now prove SSL1.1. More explicitly,
for almost every t the characteristic is in L2(R), so its probability
measure has the L2 inverse-Fourier density; these densities identify
the original time-space occupation by testing against compact smooth
functions. This is real Euclidean Fourier inversion, not inversion
after periodization.

## SSL6. Strong density convergence, including finite-head source traces

The right side of SSL5.2 is an integrable envelope independent of
head size and of the initial probability. Hence its frequency tails
tend to zero uniformly in all finite heads and the infinite law.
For the raw PTD clocks, CFU identifies the finite-head path limit.
At every deterministic time, position is continuous, so the spatial
characteristics converge pointwise for every real xi.

Bounded convergence on a compact (t,xi) set, followed by the uniform
frequency-tail estimate, gives

    int_J int_R |f_N(t,xi)-f(t,xi)|^2 dxi dt ->0.

Plancherel yields strong L2(J times R) convergence of their spatial
occupation densities. Uniform spatial tightness of the actual laws
then gives strong L1 convergence: use Cauchy--Schwarz on a compact
spatial interval and the actual probability tails outside it. For a
fixed initial law, tightness follows from the stable upper bounds and
compact containment; a finite positive moment is a convenient direct
sufficient condition. No unproved convergence of entropy is used.

## SSL7. Scope for the research problem

The infinitely many radial perturbations can generate singular full
phase occupation and purely singular spatial marginals at a dense
set of prescribed times. Nevertheless, for the fixed sufficiently
large spatial base B above, their ACTUAL spatial occupation is L2
on every positive-time compact interval, uniformly from arbitrary
initial anchors. This is the exact distinction needed before using
the saved rank-density rigidity or an original receiver-energy test.

It is not an L2 theorem for general bounded mark-dependent kernels.
Its sparse spatial-frequency word structure is essential. Nor does
it alone give a uniform classical Holder estimate under arbitrary
kinetic rescalings: that is a different quantifier and is already
handled for this wide-gap proper class by the separately saved RSH
argument. The exact unrestricted target remains unresolved.
