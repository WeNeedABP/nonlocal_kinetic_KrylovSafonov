# Two adjacent Fourier interactions: a uniform geometric kernel bound

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: written proof, independent audit requested. This is the geometric
kernel needed for T^2 F0 with arbitrary dense packets. The parent note
handles the complete Jensen expansion and coefficient-measure order.
No summation of the full Neumann series is asserted.

Inputs read: `../2026-10-29-window/trace_one_interaction_dense_packet_occupation.md`
and BCS2 of `../2026-10-29-window/trace_bounded_copy_spectrum_uniform_occupation.md`.
Use their Fourier convention, stable measure nu(dw)=|w|^(-d-sigma)dw,
0<sigma<2, and put p=1+sigma.

## SPK1. The fixed-later-interaction geometry

Let u<s<t, with the earlier interaction at u and the later interaction at
s. Set k=s-u and h=t-s. At the terminal frequency (xi,0), write the later
shift as (n1,m1) and the earlier shift as (n2,m2). The frequency variables are

    A=h xi+m1,       X=xi+n1,
    B=A+k X,
    X2=xi+n1+n2,     Y2=B+m2.

The later mark sees h xi; the earlier mark sees B. Their free flight
dampings are exp(-c h^p|xi|^sigma) and
exp(-c integral_0^k |A+r X|^sigma dr).

Fix a buffered terminal interval [a,b], a>0. Whenever u>=a/3, the free
factor before the first interaction obeys

    |F0(u,X2,Y2)|^2
                  <=exp[-c(|X2|^sigma+|Y2|^sigma)],

uniformly over the initial probability. Constants below may depend on
a,b,d,sigma and the positive free damping coefficient. Define I_k by

    I_k(w1,w2;n1,m1,n2,m2)
       = integral_0^b dh integral_(R^d) dxi
          exp{-c[h^p|xi|^sigma
                    +integral_0^k |A+rX|^sigma dr
                    +|X2|^sigma+|Y2|^sigma]}
          min(h^2|xi|^2|w1|^2,1) min(|B|^2|w2|^2,1).

The required order is crucial: n1,m1 are FIXED while k and w2 are
integrated; n2,m2 may be selected arbitrarily for each k,w2. There is an
integrable outer-mark weight W_sigma such that

    sup_(n1,m1) integral_0^b dk integral nu(dw2)
                       sup_(n2,m2) I_k
                              <=C W_sigma(w1),         (SPK1)

where one admissible choice, for 0<r=|w1|<=1, is

    W_sigma(r)=r^(1+sigma)(1+|log r|),       sigma<1,
    W_1(r)=r^2(1+|log r|)^2,               sigma=1,
    W_sigma(r)=r^2,                         sigma>1,

and W_sigma(r)=1 for r>1. In particular integral W_sigma(w1)nu(dw1)<infinity.

Taking the supremum over the later frequency separately at each k,w2
would lose the small-k argument below. SPK1 deliberately does not do that.

## SPK2. A normalized affine-flight lemma

For arbitrary fixed vectors M,N in R^d, tau>0, and w in R^d, define

    S(tau,w;M,N)=sup_(1<=|e|<=2,z>=0)
       exp[-c z^p-c integral_0^tau
                            |z e+M+r(e+N)|^sigma dr]
       min(|z e+M+tau(e+N)|^2|w|^2,1).

Then, uniformly in M,N and T>0,

    integral_0^T dtau integral nu(dw) S(tau,w;M,N)
                       <=C[1+log_+ T].                (SPK2)

Here is a full proof. Affine coercivity, by rescaling to the unit interval
and compactness, gives constants depending only on sigma such that

    integral_0^tau |A+rX|^sigma dr
       >=c_sigma(tau |A|^sigma+tau^p |X|^sigma),
    integral_0^tau |A+rX|^sigma dr
       >=c_sigma tau |A+tau X|^sigma.                 (SPK3)

These hold in every dimension; they do not require convexity when sigma<1.

For tau>=1, the second bound permits a supremum over the endpoint velocity,
so

    S(tau,w;M,N)<=C min(tau^(-2/sigma)|w|^2,1).

Integrating this radial weight against the entire stable measure gives
C/tau. This is the logarithmic, rather than divergent, large-tau cost.

For 0<tau<=1, the first bound and the elementary reverse triangle estimates
give

    integral_0^tau |z e+M+r(e+N)|^sigma dr
      >=c tau |M|^sigma+c tau^p |N|^sigma
                                  -C tau z^sigma-C tau^p.

Because p=1+sigma>sigma and tau<=1, a fixed portion of exp(-c z^p)
absorbs exp(C tau z^sigma+C tau^p), with only a constant loss. The endpoint
norm is at most |M|+tau|N|+2z+2. Splitting its squared radial mark factor,
then taking the z supremum under the remaining exponential, yields

    S(tau,w;M,N)
      <=C exp[-c tau |M|^sigma-c tau^p |N|^sigma]
        {min((|M|+tau|N|)^2|w|^2,1)+min(|w|^2,1)}.

The full stable mark integral is bounded by

    C exp[-c tau |M|^sigma-c tau^p |N|^sigma]
                          (|M|^sigma+tau^sigma|N|^sigma+1).

Its tau integral on (0,1] is uniformly bounded. Indeed the first term is
paid by integral |M|^sigma exp(-c tau |M|^sigma)dtau; the second is paid
by the substitution v=|N|^sigma tau^p, since p-1=sigma; the last term
is bounded by one. This proves SPK2, including arbitrarily large fixed
velocity shift M and spatial shift N.

## SPK3. Dyadic large spatial frequencies

Restrict the xi integral defining I_k to a shell R<=|xi|<=2R, with
R=2^j>=1. Write xi=R e and set

    z=h R^(sigma/p),       tau=k R^(sigma/p),
    M=m1/R^(1/p),          N=n1/R,
    w2'=R^(1/p)w2.

The middle-flight exponent becomes EXACTLY

    integral_0^tau |z e+M+r(e+N)|^sigma dr,

and the outer-flight exponent is comparable to z^p. The later mark obeys

    exp(-c z^p) min(C z^2 R^(2/p)|w1|^2,1)
       <=C min(R^(2/p)|w1|^2,1) exp(-c' z^p).

Retain a positive portion of this exponential for SPK2. For fixed xi,k,
the free-before velocity factor has the line integral bound

    integral_0^infinity
      exp{-c|R^(1/p)[z e+M+tau(e+N)]+m2|^sigma} dz
                                           <=C R^(-1/p),

uniformly in every shift; project onto e/|e| to see this. Since
dh=R^(-sigma/p)dz, these two powers give exactly R^(-1). The remaining
free-before spatial factor integrates over any xi shell to at most

    integral_(R^d) exp[-c|xi+n1+n2|^sigma]dxi<=C.

Taking the supremum of the other nonnegative factors while performing
these two integrations gives, uniformly in n2,m2,

    I_(k,R)
      <=C R^(-1) min(R^(2/p)|w1|^2,1)
                S(k R^(sigma/p),R^(1/p)w2;M,N).        (SPK4)

The normalized M,N remain fixed while k,w2 are integrated for this shell.
Under the mark scaling, nu(dw2)=R^(sigma/p)nu(dw2'); meanwhile
dk=R^(-sigma/p)dtau. These factors cancel exactly. Applying SPK2 up to
T=b R^(sigma/p) proves

    integral_0^b dk integral nu(dw2)
                         sup_(n2,m2) I_(k,R)
       <=C_b R^(-1) min(R^(2/p)|w1|^2,1)(1+log R),      (SPK5)

uniformly in the fixed later frequencies n1,m1. All dimensions have been
paid through the translated integrable spatial exponential; no count of
packet support or orthogonality is used.

Summing SPK5 over dyadic R gives the weight stated in SPK1. For |w1|<1,
split at R=|w1|^(-p). Below that scale the summands are
|w1|^2 R^(2/p-1)(1+log R). If p<2 the last scale dominates, producing
|w1|^p(1+|log|w1||); if p=2 the logarithmic sum gives
|w1|^2(1+|log|w1||)^2; if p>2 the sum is bounded by C|w1|^2.
The scales above the split are bounded by the corresponding quantities.
For |w1|>=1, sum R^(-1)(1+log R)<infinity.

Each resulting small-mark exponent is strictly larger than sigma. The
logarithms do not affect stable integrability. Equivalently one may use
a simpler bound C min(|w1|^beta,1) for any fixed
sigma<beta<min(1+sigma,2).

## SPK4. Bounded spatial frequencies

On |xi|<=1, the later mark is at most C_b min(|w1|^2,1), and h ranges
over a bounded interval. Discard both free-before factors, including all
dependence on n2,m2. At fixed h,xi,n1,m1, the complete inner mark integral
is a constant times |A+kX|^sigma. Hence its time integral is bounded by
the exact free-hazard identity

    integral_0^b exp[-c integral_0^k |A+rX|^sigma dr]
                                      |A+kX|^sigma dk <=1/c.

This is uniform even when the affine frequency passes through zero.
The bounded h interval and bounded xi volume prove the low-frequency
part of SPK1 with weight C min(|w1|^2,1). No inverse |xi| factor is used
at xi=0.

## SPK5. Early first interaction: the two complementary long-flight cases

If u<a/3 and t>=a, then h+k=t-u>=2a/3. Thus either h>=a/3 or k>=a/3.
These cases do not need free-before coercivity at u.

If h>=a/3, the outer damping is at most exp(-c_a|xi|^sigma). The whole
remaining earlier-interaction positive measure has mass at most q=epsilon/a0
by BCS2's hazard contraction, after discarding |F0|<=1. The outer stable
mark integral is a constant times |h xi|^sigma, and its product with this
exponential is integrable over all xi and bounded h. This pays the whole
early-interaction measure in this case.

If k>=a/3, the middle affine damping gives

    integral_0^k |A+rX|^sigma dr>=c_(a,b)(|A|^sigma+|X|^sigma).

Discard F0, use the earlier coefficient's total-variation bound, and
integrate its complete mark factor first. The result is C epsilon |B|^sigma.
Because k<=b, |B|^sigma<=C_b(|A|^sigma+|X|^sigma). Absorbing this polynomial
into half the middle damping leaves

    C epsilon exp[-c(|h xi+m1|^sigma+|xi+n1|^sigma)].

The remaining outer h,xi,w1 integral is precisely ODP's one-interaction
geometric kernel, with its integrable mark weight. The earlier time interval
has bounded length. This closes the second early-time case.

## SPK6. Application and scope

For the positive two-interaction word measure, its total mass at each
terminal frequency is at most q^2. Jensen therefore places q^2 before the
word integral of |F0|^2. In the u>=a/3 part, keep s,w1,n1,m1 fixed, apply
SPK1 after using the earlier variation budget epsilon, and only then use
the later variation budget epsilon. The time dependence of the earlier
packet is harmless because SPK1 permits arbitrary n2,m2 at every k,w2.
The time dependence of the later packet is harmless because its time s
was fixed throughout that estimate.

Together with the two early-time cases this gives the candidate bound

    integral_a^b dt integral_(R^d)
                  |T^2 F0(t,xi,0)|^2 dxi
                              <=C_(a,b,d,sigma,a0) q^2 epsilon^2.

This application must retain the measure order just described; replacing
both frequency measures by pointwise suprema before the k,w2 integration
is not licensed. The parent task is recording that full expansion separately.

The argument pays arbitrary velocity frequencies, dense spatial supports,
all stable marks, and all initial phase probabilities. It is a finite
second-order statement. It supplies neither a uniform growth estimate
for T^r F0 as r grows nor an L2 summation of the full Neumann series.
