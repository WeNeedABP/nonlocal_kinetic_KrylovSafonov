# Nonzero velocity fixes the contrast order of the radial power template

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written proof; independent audit requested.
Abbreviation: NVC.

This resolves the p^(-sigma/2) gap in the center-only contrast test for
one velocity dimension. For the HCP radial-power template, nonzero
incoming velocity makes that extra power necessary, with a logarithmic
improvement. A matching sufficient construction works in every dimension.
All statements about a sharp order are **within this explicit profile
template**; the unrestricted kinetic Holder problem is still open.

## NVC1. Main conclusions

Set

    a_sigma=(sigma+3)/2,       b_p=p log(1/p),
    0<p<=p_0<min(sigma/2,exp(-2)).

The number p_0 may be decreased by structural constants below.

1. **Improved sufficient contrast, every d.** The complete HCP family
   `f_r=rho_r^p sin log(1/rho_r) chi_x chi_v` has a measurable even
   [lambda,Lambda] row and a uniformly bounded actual forcing whenever

       Lambda>=C_(d,sigma)(1+lambda) b_p^(-a_sigma).         (NVC1)

   Its interior exponent obstruction remains every alpha>p/(1+sigma).

2. **Necessary contrast, d=1.** If that entire family, or the sequence
   explicitly specified in NVC6, has any admissible rows with uniformly
   bounded actual forcing, then

       Lambda/lambda>=c_sigma b_p^(-a_sigma).              (NVC2)

   This tests a true radial maximum at nonzero incoming velocity. It
   is stronger than the center-only p^(-3/2) condition in TCA.

Thus for every fixed lambda, the necessary and sufficient contrast
orders for this family agree in d=1 up to fixed multiplicative constants.
The requirement still diverges as p decreases to zero. In particular,
this construction cannot refute the fixed-parameter some-exponent target.

As a consequence of the sufficient construction, any successful target
estimate at fixed lambda and sufficiently large Lambda must use an
exponent no larger than

    C_(d,sigma) [(1+lambda)/Lambda]^(2/(sigma+3))
                     /log[Lambda/(1+lambda)].              (NVC3)

This is a necessary upper restriction on a proposed structural theorem;
it is not a matching lower regularity theorem for all rows.

## NVC2. A logarithmic improvement to the complete curvature construction

Only HCP3 changes. Keep its full profile, exact P_r,N_r, core geometry,
upper curvature bound, transport bound, and Pucci interpolation. Instead
of R_p=256/sqrt(p), choose

    R_p=256/sqrt(b_p),       delta_p=sqrt(b_p)/16.            (NVC4)

For each departure radius rho, choose the same positive/negative sine
peak annuli, centered at radii L_+rho,L_-rho with
`R_p<=L_+,L_-<exp(2pi)R_p` and logarithmic width delta_p.
The exact receiving-radius estimate (HCP9) gives a phase error at most

    delta_p+8/R_p <=sqrt(b_p)/8.

Moreover, writing L=log(1/p),

    log(R_p/3)=L/2-(log L)/2+log(256/3)>=L/3

for L>=2. Hence each actual receiving amplitude is at least

    (R_p/3)^p rho^p >=(1+b_p/3)rho^p.

The receiving sine has absolute value at least 1-b_p/128 with the
selected sign. Since b_p<1,

    (1+b_p/3)(1-b_p/128)>=1+b_p/4.

Both actual receivers therefore exceed the full departure amplitude
by at least b_p rho^p/4 in the selected sign. Consequently

    delta_w^2 f_r>=b_p rho^p/2 on A_+,
    delta_w^2 f_r<=-b_p rho^p/2 on A_-.

Their stable annular masses are at least
`c delta_p R_p^(-sigma)rho^(-sigma)`. Thus the exact FULL curvature
satisfies

    P_r,N_r>=c_(d,sigma) b_p^((sigma+3)/2) rho^(p-sigma).    (NVC5)

The core is chosen as a fixed sufficiently small multiple of R_p^(-1)
after fixing p. This keeps all receivers in the region where the cutoffs
are one, exactly as in HCP. The upper bounds for P_r+N_r and transport
remain uniform in p. HCP4--6 now prove (NVC1) with no other modification.
All exterior values, cutoffs, forcing, and exact row realization are
retained. No simultaneous p/r limit is used in that PDE construction.

## NVC3. Exact normalized curvature at nonzero velocity in d=1

Let theta_p=arctan(1/p) as in TCA, and define the even function

    phi_p(u)=|u|^p[cos log|u|-p sin log|u|],  u!=0,
    phi_p(0)=0.

At u=1, phi_p(1)=1 and phi_p'(1)=0. The centered normalized curvature is

    D_p(y)=phi_p(1+y)+phi_p(1-y)-2,             y>=0.        (NVC6)

For an uncut radial profile with departure phase theta_p, the actual
centered difference is sin(theta_p) D_p(y). Define

    P_*(p)=sin(theta_p) integral_0^infinity (D_p(y))_+
                                                    y^(-1-sigma)dy,
    N_*(p)=sin(theta_p) integral_0^infinity (D_p(y))_-
                                                    y^(-1-sigma)dy. (NVC7)

The half in the generator and the two equal mark directions cancel,
so these are the actual one-dimensional positive/negative curvature
masses at unit departure radius. We prove

    c_sigma b_p^a_sigma<=P_*(p)<=C_sigma b_p^a_sigma,
    N_*(p)->D_*sigma>0,                                   (NVC8)

where

    D_*sigma=integral_0^infinity
       [2-cos log(1+y)-cos log|1-y|] y^(-1-sigma)dy.         (NVC9)

The value at the single point y=1 is immaterial. The positive mass
need not have a single limiting coefficient after division by b_p^a:
the favorable radial peaks lie on a fixed logarithmic lattice. Two-sided
structural constants, rather than an invented exact coefficient, are
the conclusion required here.

## NVC4. No positive curvature survives on a fixed nonzero mark interval

For y near zero, differentiation gives

    phi_p'(u)=-(1+p^2)u^(p-1)sin log u,
    phi_p''(1)=-(1+p^2).

Uniform Taylor bounds on u in [1/2,3/2] imply
`D_p(y)<=-c y^2` for all sufficiently small y>0 and small p.

At p=0 and y!=1,

    D_0(y)=cos log(1+y)+cos log|1-y|-2<=0.

Equality would require both receiving radii to be integer powers of
e^(2pi). If 0<y<1, then 1+y is strictly between 1 and 2, so cannot
be such a power. If y>1, the two receiving radii differ by two. Writing
them as e^(2pi m)>e^(2pi n) would have m>=1 and n<=m-1, so their
difference is at least e^(2pi)-1>2. Thus D_0(y)<0 for every finite
nonzero y other than the irrelevant singular point y=1.

A neighborhood of y=1 also has a uniform negative margin for small p:
phi_p(1+y) tends uniformly there to cos log(1+y), which is bounded
strictly below one, while

    |phi_p(1-y)|<=(1+p^2)^(1/2)<=1+C p^2

when |1-y|<=1. Therefore, for every fixed Y>1, after decreasing p_0
if necessary,

    D_p(y)<=0 on 0<=y<=Y.                                  (NVC10)

Compact intervals away from zero and one use the strict D_0 sign and
uniform convergence. This is the key difference from the center test:
positive marks at nonzero incoming velocity must escape to infinity
in normalized coordinates as p decreases to zero.

## NVC5. Positive marks begin at radius [p log(1/p)]^(-1/2)

Put tau=log y for y large. A uniform fourth-order Taylor expansion
of the complex power gives

    [phi_p(y+1)+phi_p(y-1)]/2
      =y^p {cos tau-p sin tau
               +y^(-2) Re[B_p exp(i tau)]+O(y^(-4))},      (NVC11)

where

    B_p=(1+i p)(p+i)(p+i-1)/2.

The remainder is uniform for 0<=p<=p_0 and y>=Y. At p=0 and phase
zero modulo 2pi,

    Re B_0=-1/2.

Choose a small fixed phase neighborhood and then p_0 small and Y large.
On that neighborhood the y^(-2) coefficient is bounded above by a
negative fixed constant, and the fourth-order remainder can be absorbed
into half that negative term.

There are fixed epsilon,c,C>0 such that, when
`log Y<=tau<=epsilon/p`, positivity of D_p(exp tau) forces

    dist(tau,2pi Z)^2+exp(-2tau)<=C p tau,                 (NVC12)

and in that case

    0<D_p(exp tau)<=C p tau.                               (NVC13)

Here is the sign calculation underlying these two facts. Outside a
small fixed neighborhood of 2pi Z, `cos tau-p sin tau` has a fixed
negative deficit from one. The bounded factor exp(p tau)<=exp(epsilon)
and the O(y^(-2)) term cannot erase that deficit when epsilon is small
and Y is large. Inside that neighborhood, writing delta for the signed
phase distance,

    cos delta-p sin delta-1<=-c delta^2+C p^2,
    exp(p tau)-1<=C p tau.

The negative y^(-2) term in (NVC11) is retained. Since tau>=1 and
p<=1, the C p^2 error is absorbed into C p tau. This proves
(NVC12)--(NVC13).

For tau>=epsilon/p, the crude bound |D_p(exp tau)|<=C exp(p tau)+2
shows that the weighted positive tail is O(exp(-c_sigma/p)), negligible
relative to every fixed power of b_p.

To bound the remaining positive mass, split tau into neighborhoods of
tau_n=2pi n. Equations (NVC12)--(NVC13) show that their positive portions
have width at most C sqrt(p n), height at most C p n, and require

    exp(-4pi n)<=C p n.                                    (NVC14)

Let n_*(p) be the first index satisfying this last inequality with a
sufficiently large fixed C. Then n_*<=C log(1/p), and

    exp(-2pi sigma n_*)<=C [p log(1/p)]^(sigma/2).

The weighted mass is consequently at most

    C sum_(n>=n_*) (p n)^(3/2) exp(-2pi sigma n)
       <=C p^(3/2) [log(1/p)]^(3/2)
                              [p log(1/p)]^(sigma/2),

which is the upper bound in (NVC8). The finite range y<=Y contributes
nothing by NVC10, and the very remote tail was already paid.

For the matching lower bound, take a large fixed K and choose a lattice
point tau_n so that

    K b_p^(-1/2)<=exp(tau_n)<exp(2pi)K b_p^(-1/2).

For small p, tau_n lies between (1/3)log(1/p) and (2/3)log(1/p).
On a fixed small multiple of sqrt(b_p) around tau_n, expansion (NVC11)
gives

    [phi_p(y+1)+phi_p(y-1)]/2-1>=c b_p.                    (NVC15)

Indeed exp(p tau)-1>=b_p/3 up to a smaller fixed error;
the phase deficit is O(b_p) with an arbitrarily small coefficient
by choosing the interval narrow; the term p|sin tau| is o(b_p);
and y^(-2)<=C b_p/K^2 is made small by K. The fourth-order term is
smaller still. The interval has logarithmic width c sqrt(b_p) and
stable weight comparable to b_p^(sigma/2), proving the lower bound
for P_*(p).

For the negative mass, near zero D_p is bounded by C y^2; near y=1
it is uniformly bounded; and at infinity it is at most
C(1+y^(sigma/2)) for p<=sigma/2. These are integrable against the
corresponding stable weights. Dominated convergence yields N_*(p)
tending to D_*sigma in (NVC9), which is finite and strictly positive.
This completes (NVC8).

## NVC6. Transfer to actual bounded smooth profiles and the source norm

Keep p fixed. Let

    a_n=exp[-theta_p-2pi n],
    r_n=a_n^2,
    v_n=a_n sqrt(1-a_n^2),
    x_n=0.

Then rho_(r_n)(0,v_n)=a_n exactly, the departure phase is theta_p,
and the incoming normalized velocity tends to one. Under w=a_n y,
the two receiving radii divided by a_n are

    sqrt[(sqrt(1-a_n^2)+-y)^2+a_n^2].

They tend to |1+-y|. The complete cutoff curvature masses therefore
satisfy

    P_(r_n)(0,v_n)/a_n^(p-sigma)->P_*(p),
    N_(r_n)(0,v_n)/a_n^(p-sigma)->N_*(p).                   (NVC16)

To justify the limit, near y=0 the rescaled profiles have uniform
second derivatives because their departure radius is one and their
incoming velocity tends to one. Away from zero, the absolute second
difference is bounded by C(1+|y|^p). Both dominate the stable integral
when p<sigma. The cutoffs tend to one at every fixed receiver and only
remove an integrable remote tail. Thus actual receivers and actual
departures, not an informal homogeneous substitute, are transferred.

At x=0 the spatial derivative of the radius and position cutoff is
zero. Hence the actual transport is zero even though v_n is nonzero.
If Lambda P_*(p)<lambda N_*(p), every admissible maximal generator has
a strict negative multiple of a_n^(p-sigma) at these points. The
extremal operator is continuous for each fixed smooth profile, so the
same sign holds on an open neighborhood after reducing the constant.
The exact stationary equation then forces an essential source norm
at least c a_n^(p-sigma), which diverges. Therefore uniformly bounded
forcing requires

    Lambda/lambda>=N_*(p)/P_*(p)>=c_sigma b_p^(-a_sigma),

proving NVC2. This necessity applies to arbitrary choices of row, not
only the constructive row in HCP/NVC2.

## NVC7. Inverting the contrast and stating the precise limitation

For p<exp(-1), p log(1/p) is increasing in p. For large contrast K,
the inverse scale of K^(-1/a_sigma) under this function is

    p asymptotic to a_sigma K^(-1/a_sigma)/log K

up to fixed constants (indeed the leading equivalence holds). Choosing
such a p in the sufficient construction proves NVC3. In d=1 the
necessary condition for this template has the same order, for each
fixed lambda. This class cannot produce a sequence p decreasing to
zero while both ellipticity constants remain fixed.

The full target could still have a valid much smaller exponent, or a
counterexample with a genuinely different profile. Neither conclusion
is supplied here. In dimensions at least two, near-orthogonal marks
can align two receivers at finite normalized radius, so the d=1
necessity is deliberately not asserted there. That geometry is a
separate possible improvement of the sufficient contrast.

## Exact dependencies and audit scope

HCP supplies the complete smooth profile, its uniform derivative/tail
bounds, exact Pucci interpolation, forcing verification, and explicit
spatial-pair exponent test. TCA supplies the true radial phase and
clarifies why the center-only contrast is insufficient. Every new
nonzero-velocity sign, asymptotic order, cutoff transfer, and quantifier
is proved above. No numerical experiment or external theorem is a
proof premise. Independent review is requested.
