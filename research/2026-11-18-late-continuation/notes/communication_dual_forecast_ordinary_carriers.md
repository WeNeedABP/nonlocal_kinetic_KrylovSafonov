# One actual row can write two ordinary crossing-forecast carriers

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **DTO31**, version 1.
Status: auxiliary full-law construction. Independent audit requested.
This is not a native sharp profile or a target counterexample.

For every stable order and every D strictly between max(1,sigma)/2
and one, one fixed positive ellipticity ratio admits an actual scalar
kinetic law whose two fixed crossing forecasts both have ordinary-time
carriers of packing dimension at most D, on a nonzero genuinely retained
population. Its full free-phase occupation is singular. The certified
sum of dimensions stays above one, so this does not imply singular
ordinary (t,x) occupation.

This gives a concrete positive answer to part of the two-focus probe
in TFL31: the two codes can coexist on one row. Their cost is the
halved logarithmic scale density, rather than a free duplication of
the scalar digit construction.

## 1. Exact source and statement

The complete LVC29 source, blob
c95a619e834cacec42042ac15f4505fac8e18587, supplies the scalar periodic
concavity test and its ordinary random-time digit argument. The full
TCS31 version 2 source, blob
d50046ea64d7bc0a0215c92f3780d1c4554818f6, supplies the exact nonlinear
crossing-forecast increment and the nonincreasing own-history retention.
Both were read completely and the changes needed here are proved below.

Fix 0<sigma<2 and

                          max(1,sigma)/2 < D < 1.             (DTO1)

There are one lambda>0, a small H>0, and a deterministic Borel original
row

                lambda <= q(t,x,v,w) <= 1,   q(w)=q(-w),      (DTO2)

with conservative actual kinetic laws, retaining the entire measure
nu(dw)=|w|^(-1-sigma)dw. Start at (X_0,V_0)=(0,1).
Take spatial foci a_0=-2 and a_1=2 and define, for v>0,

                         F_j=t+(a_j-x)/v.                    (DTO3)

Let Q_t=sup_(s<=t)|V_s-1|, and take a nonincreasing Lipschitz
chi:[0,infinity)->[0,1], equal to one on [0,1/8] and zero on
[1/4,infinity). Put J_t=chi(Q_t). There are deterministic Borel sets
E_0,E_1 in R with

    dim_P E_j <= D,
    E integral_0^H J_t 1_(F_j(t,X_t,V_t) notin E_j)dt = 0,
    E integral_0^H J_t dt >= 3H/4.                           (DTO4)

The expression with J=0 is set to zero without evaluating the forecast
at a nonpositive velocity. In particular the same carrier assertion
holds on the genuine live interval before the first exit
|V-1|>=1/8, without conditioning that law on future survival.

Since

    V=(a_1-a_0)/(F_1-F_0),
    X-tV=a_0-V F_0,                                         (DTO5)

the weighted ordinary free-phase measure in (X-tV,V) is carried by a
Borel set of packing dimension at most 2D<2. It is therefore singular.
Every law of the constructed row from this entrance obeys (DTO4).

There are full finite-band approximations with the SAME bounds whose
weighted two-forecast occupation measures are absolutely continuous
and converge along the constructing subsequence to the singular
measure in (DTO4). Thus no uniform integrability of those two-forecast
densities is available. No claim about the ordinary (t,x) projection
is made.

## 2. Interleaved scales and the true physical annuli

Choose

    0<p<min(1,sigma),
    0<c<min(1,(2-sigma)/(2-p)),
    1-c/2 < D.                                              (DTO6)

These choices are possible precisely under (DTO1). Indeed the supremum
of c as p approaches min(1,sigma) is min(1,2-sigma).

Let B be a sufficiently large integer, set

                 r_m=B^(-m),       f=B^(-c),                 (DTO7)

and assign even m to focus 0 and odd m to focus 1. Ignore a finite
initial segment of scales as specified below. Write
z(y)=dist(y,Z) and let phi be a smooth periodic mollification of z^p
at radius eta f, with eta fixed sufficiently small. Then

    phi>=0, ||phi||_infinity+[phi]_(C^p)<=C_p,
    ||phi''||_infinity<=C f^(p-2).                           (DTO8)

For z(y)>=2f and |u|/z(y) in a fixed interval strictly inside (1/4,1/2),
the exact concavity estimate is

                  phi(y+u)+phi(y-u)-2phi(y)<=-c_p z(y)^p.    (DTO9)

Choose a velocity cutoff eta_v equal to one on [1/4,2] and zero
outside (1/8,3). At scale m, with j its assigned parity, use

                   Phi_m(t,x,v)=eta_v(v)phi(F_j/r_m).        (DTO10)

It is smooth and bounded, is zero near v=0, and T Phi_m=0 everywhere.

The row multipliers will be supported in |x|<1 and 1/2<v<3/2.
There, 1<=|a_j-x|<=3. At a source write R=a_j-x, and put
y=F_j/r_m, u=R w/(r_m v^2), e=r_m v/R. The TRUE receiving increments are

    (F_j(v+w)-F_j(v))/r_m=-u/(1+eu),
    (F_j(v-w)-F_j(v))/r_m= u/(1-eu).                         (DTO11)

The sign of R is allowed to be negative. The nonlinear perturbation
of (DTO9) is bounded by C |e|^p z(y)^(2p), using the uniform C^p norm.
Choose the first retained m large enough that |e| is uniformly small
and every selected mark is smaller than 1/8. Then the paired negative
margin remains at least c_p z^p/2 for both foci.

Construct continuous multipliers A_m(t,x,v,w) in [0,1], even in w,
supported where |x|<1, 1/2<v<3/2, z(F_j/r_m)>f, and

       1/4<|u|/z(F_j/r_m)<1/2,   delta_w^2 Phi_m<0.

They equal one on a fixed smaller relative annulus whenever
|x|<=1/2, 3/4<=v<=5/4 and z>=2f. As in TCS, use a continuous cutoff
in -delta_w^2 Phi_m/z^p, with denominator used only where z>f.
All cutoffs vanish outside the stated source region. Their physical
mark envelopes satisfy, uniformly on that region,

                         c_1 f r_m < |w| < C_1 r_m.         (DTO12)

The constants are independent of m and of its assigned focus.
Since fB=B^(1-c) tends to infinity, enlarge B so these envelopes
for successive m are disjoint. Define ONE actual row

    q=lambda+(1-lambda) sum_m A_m,
    q_N=lambda+(1-lambda) sum_(m<=N) A_m.                    (DTO13)

At every sender and physical mark at most one summand is nonzero.
This proves (DTO2). The second focus has not been given a separate
copy of the stable activity.

## 3. Full generator estimate for either assigned digit

At an inner source |x|<=1/2, 3/4<=v<=5/4, the scale-m perturbation
is nonpositive and, where z(F_j/r_m)>=2f, contributes at most

                     -c_0 r_m^(-sigma).                     (DTO14)

The change of variables in (DTO11) has stable factor
(|R|/(r_m v^2))^sigma, bounded above and below by constants times
r_m^(-sigma). The estimate uses p<sigma and bounded lattice distance.

The full baseline contributes at most

                      C lambda r_m^(-sigma) f^(p-sigma).

To see this, on sufficiently small marks the original v-Hessian is
bounded by C[r_m^(-2)f^(p-2)+r_m^(-1)f^(p-1)]. On intermediate marks
use the C^p increment bound and on all remaining tails use boundedness
of (DTO10). The fixed velocity cutoff and the region near v=0 cost
only a bounded outer contribution, absorbed since r_m<1.

Every finer perturbation, regardless of its focus, lies in
|w|<=C_1 r_m/B. Its whole adverse contribution is bounded using that
same Hessian by

                  C r_m^(-sigma) f^(p-2) B^(-(2-sigma)).

Every coarser perturbation lies outside |w|>=c_1 f B r_m, and its whole
adverse contribution is at most

                  C r_m^(-sigma) (fB)^(-sigma).

These are full-region estimates; they do not multiply by the number
of bands. Thus

    (T+L_q)Phi_m <= r_m^(-sigma)
       [-c_0 1_(z(F_j/r_m)>=2f)
        +C{lambda f^(p-sigma)
                  +f^(p-2)B^(-(2-sigma))+(fB)^(-sigma)}].     (DTO15)

The restrictions in (DTO6) make the last two errors tend to zero as
B grows. Given a desired small digit error delta>0, choose B large
enough to make them sufficiently small and then choose one fixed
lambda>0 sufficiently small to pay the baseline term.

Let g_m be a smooth periodic function of F_j/r_m, zero for z<=2f,
one for z>=3f, between zero and one, with Lipschitz constant C/(f r_m)
as a function of F_j. For suitable fixed kappa>0 and arbitrarily
small epsilon>0, (DTO15) gives

            (T+L_q)Phi_m <= r_m^(-sigma)[-kappa g_m+epsilon]  (DTO16)

at every stated inner sender. The constants are independent of m.
This is an ordinary-time estimate, so unlike TCS's terminal estimate
it does not require the errors to be o(f^p).

## 4. Genuine full law, quiet retention and positive mass

For fixed N the perturbation above the full lambda-stable baseline
has bounded rate and continuous sender multipliers. Ordinary Poisson
interlacing constructs q_N without removing any inner or outer marks.
The uniform stable maximal estimate is

    P(sup_(u<=h)|V_(S+u)-V_S|>a | F_S)
                              <=C_sigma h a^(-sigma) wedge 1. (DTO17)

It follows by large-mark compensation and the full small compensated
martingale bracket. Symmetric annular drifts vanish. Its bounded
fractional-moment consequence is valid for every
0<b<min(1,sigma).

The finite laws are tight on every finite horizon. The omitted
perturbations in q-q_N have |w|<=C r_N uniformly at every sender.
On each smooth compact test their entire paired generator error is
therefore bounded by C r_N^(2-sigma). Fixed-head generator images are
continuous. Their localized martingale identities pass first through
a fixed head, then N to infinity. Small-mark bracket tails rule out
an added continuous martingale. This gives a conservative actual law
of the exact Borel row (DTO13), and its original kinetic identity
X_t=integral_0^t V_s ds. No special law selection is used in the
inequalities below.

Take H<1/4 small enough that (DTO17), with a=1/8, is at most 1/4.
Then on an event of probability at least 3/4, J_t=1 throughout [0,H].
Where J_t>0, 3/4<V_t<5/4 and |X_t|<1/2. Thus the exact inner-source
estimate (DTO16) applies whenever the weight is live.

The path J is adapted, nonincreasing and of finite variation. At
a simultaneous physical jump,

         J'Phi_m'-J Phi_m
                    =J(Phi_m'-Phi_m)+(J'-J)Phi_m'
                    <=J(Phi_m'-Phi_m),                         (DTO18)

because Phi_m'>=0. Its continuous decrease is also favorable.
This is the actual retained receiving value, not a future quiet
conditioning. Conditional Dynkin from a deterministic cell start S
therefore gives

    E[J_(S+h)Phi_m(S+h)|F_S]
       +kappa r_m^(-sigma)
                     E[integral_S^(S+h) J_t g_m(t)dt|F_S]
    <=C J_S+epsilon r_m^(-sigma)h J_S.                       (DTO19)

Choose K large enough and epsilon small enough that, for h>=K r_m^sigma,

          h^(-1)E[integral_S^(S+h) J_t g_m(t)dt|F_S]
                                                     <=delta J_S. (DTO20)

No uniform density, Markov uniqueness, or independent digit law is used.

## 5. The two ordinary-time carriers on this same law

Adjoin U uniform on [0,H], independent of the entire unconditioned
path. For one fixed parity j, use the scale subsequence m=2n+j and
nested dyadic partitions whose cell sizes h_n lie in
[K r_(2n+j)^sigma,2K r_(2n+j)^sigma]. Ignore the finite initial
indices for which these do not fit inside [0,H]. Let S_n be the
left endpoint of U's cell and let mathcal G_n reveal the cell and
the original path history through S_n. These sigma fields are nested.
Conditionally U is uniform in its cell and the original future law
has not been tilted. Equation (DTO20) becomes

                E[J_U g_(2n+j)(U)|mathcal G_n]
                                                  <=delta J_(S_n). (DTO21)

The required cross-digit estimate also uses the actual full law.
On {J_U>0}, the forecast satisfies

    |F_j(U)-F_j(S_n)|
       <=C sup_(S_n<=s<=U)|V_s-V_(S_n)|.                    (DTO22)

Indeed write X_U-X_S as the actual velocity integral and subtract
the constant-velocity characteristic; the pure h term cancels because
T F_j=0. Both velocities in the denominators stay in the compact
positive band. Moreover J_U<=J_(S_n), and Lipschitz continuity of
chi bounds its loss by the same velocity maximum, with a harmless
truncation at one.

For an earlier digit i<n, boundedness, its Lipschitz constant and the
conditional b-moment from (DTO17) consequently give

    E|J_U g_(2i+j)(U)
           -J_(S_n) g_(2i+j)(S_n)|
                           <=C (r_(2n+j)/r_(2i+j))^b
                           <=C (B^2)^(-b(n-i)).              (DTO23)

The second term is mathcal G_n-measurable. Let H_i=J_U g_(2i+j)(U)
and D_i=H_i-E(H_i|mathcal G_i). Subtracting the displayed measurable
approximation, together with its mathcal G_i conditional term,
when pairing with D_n yields

    |E D_i D_n|<=C(B^2)^(-b(n-i)),
    E|N^(-1)sum_(n<=N) D_n|^2<=C/N.                         (DTO24)

Chebyshev and Borel--Cantelli along N=k^2, then bounded interpolation,
give zero Cesaro mean almost surely. For almost every independent U,
J_(S_n)->J_U by the path's cadlag property. Equation (DTO21) then
implies, on {J_U>0},

    limsup_N N^(-1)sum_(n<=N)
        1_(dist(F_j(U)/r_(2n+j),Z)>=3f) <=delta.              (DTO25)

Run this argument for both parities on the same retained law; there
are only two null sets to remove. Define E_j by (DTO25) as a condition
on the real forecast value itself. Fubini in U gives (DTO4).

Each parity has digit base A=B^2. For j=0 its phases are A^n y;
for j=1 they are B A^n y, an irrelevant fixed dilation. A good digit
allows at most L=ceil(6fA+4) next base-A symbols. Thus, for any
delta'>delta, the same threshold-piece count as LVC gives packing
dimension at most

    [(1-delta')log L+delta'log A+H_bin(delta')]/log A
                                  =1-c/2+o_(B->infinity)(1)
                                             +O(delta').     (DTO26)

Choose p,c first with the strict margin in (DTO6), then delta, then
B sufficiently large for both the generator and count, then the one
fixed lambda. This makes (DTO26) at most D. The finite ignored prefix
does not change packing dimension.

## 6. Singular free phase and the finite-approximation UI failure

On the support of J, the forecasts lie in one fixed compact and
F_1-F_0=4/V is bounded above and below away from zero. The inverse
map (DTO5) is Lipschitz there. Products and Lipschitz images of the
packing covers give a Borel null carrier of dimension at most 2D
for the weighted ordinary free-phase law. Its mass is at least 3H/4.

For finite N, the path law of q_N is absolutely continuous relative
to the additive lambda-stable kinetic path law on every finite
horizon. Only a finite, bounded-intensity mark annulus is changed;
the usual finite-rate likelihood is valid, and evenness cancels its
symmetric drift correction. The additive kinetic stable endpoint at
each positive time has a joint phase density, as follows directly from
its integrable characteristic exponent
integral_0^t |eta+s xi|^sigma ds. Hence each weighted finite-N endpoint
submeasure, and then its time integral, has a two-forecast density
on the compact positive-velocity region.

Along the constructing weak-law subsequence, the weighted ordinary
occupation integrals converge. In a Skorokhod realization, velocities
converge at almost every physical time, their integrated positions
converge uniformly, and their running maxima converge at almost every
time. The Lipschitz chi gives J convergence there. Where the limiting
weight is positive the forecast denominators remain uniformly away
from zero; where it is zero the bounded test contribution tends to
zero. Dominated convergence proves weak convergence of the weighted
two-forecast measures.

If their densities were uniformly integrable on the one fixed compact,
the limit would be absolutely continuous. This contradicts its positive
mass and dimension below two. The conclusion concerns these genuine
full finite approximations, not a suppressed-jump proxy.

## 7. Exact limitation for the repository target

This construction writes two forecasts simultaneously on one original
row and at ordinary physical times. It retains all jumps, the actual
chronology, the common coefficient bounds, and an own-history weight.

The certified sum of carrier dimensions is above max(1,sigma), hence
above or equal to one. TFL31 needs a sum strictly below one to deduce
singularity of ordinary (t,x) occupation. No such improvement is proved.
In particular a singular time-erased free-phase law does not imply
that its time-retaining spatial projection is singular.

The construction also supplies no complementary classical native
profiles, no O(alpha) native curvature/fidelity pair, and no failure
of the requested uniform Holder conclusion. Its role is to test the
actual two-focus interface and to identify precisely the dimension
lost by sharing the physical mark scales.

