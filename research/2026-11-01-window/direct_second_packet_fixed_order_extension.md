# Fixed-order extension of the adjacent-flight packet bound

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`, with the
logarithmic outer-exponent refinement supplied independently by
`/root/direct_route`.
Status: proof candidate for every fixed interaction order; independent
audit requested. It does not provide an L2-convergent Neumann series.

Use SPK's setting in `direct_second_packet_geometric_kernel.md`:
p=1+sigma, nu(dw)=|w|^(-d-sigma)dw, and fixed buffered terminal interval
[a,b]. The key extension below retains the coefficient-measure order;
it does not make frequency choices depend on the terminal Fourier variable.

## FOP1. Shifted normalized flight lemma

For fixed M,N in R^d, C>=0, and 0<lambda<=1, define

    S_(lambda,C)(tau,w;M,N)
      =sup_(1<=|e|<=2,z>=0)
        exp[-lambda z^p-c integral_0^tau
                          |(z+C)e+M+r(e+N)|^sigma dr]
        min(|(z+C)e+M+tau(e+N)|^2|w|^2,1).

Then

    integral_0^T dtau integral nu(dw) S_(lambda,C)
      <=C0[1+log_+T+log(1/lambda)+log(1+C)],           (FOP1)

where C0 depends only on the fixed damping coefficient, d, and sigma.
It is uniform in M,N. For lambda bounded below, the simpler
C0[1+log_+T+log(1+C)] bound suffices.

To prove this, set

    tau0=min(1,lambda^(sigma/p),(1+C)^(-sigma)).

For tau<=tau0, reverse affine coercivity gives

    integral_0^tau |(z+C)e+M+r(e+N)|^sigma dr
      >=c1 tau |M|^sigma+c1 tau^p |N|^sigma
                            -C1 tau z^sigma-C1 tau C^sigma-C1 tau^p.

Write z=lambda^(-1/p)y. Since tau lambda^(-sigma/p)<=1 and p>sigma,
the negative z term is absorbed in half the outer y^p exponent with
a uniform constant. The other two negative terms are bounded uniformly.
The endpoint mark factor is split into the fixed-frequency contribution
|M|+tau|N| and the uncertain contribution z+C+tau. Taking the y supremum
under the remaining exponential before the stable mark integral gives

    integral nu(dw) S_(lambda,C)
      <=C exp[-c tau |M|^sigma-c tau^p |N|^sigma]
          [|M|^sigma+tau^sigma|N|^sigma
                          +lambda^(-sigma/p)+(1+C)^sigma].

The first two terms integrate uniformly by the same two hazard substitutions
as SPK2. The last two integrate to a constant because of the definition
of tau0. For tau>=tau0, endpoint affine coercivity gives C/tau after
the entire stable mark integral. Its integral up to T is bounded by
C log_+(T/tau0), proving FOP1.

In particular sharing a fixed outer exponent among r-1 flights changes
this estimate by a logarithmic log r term, not a power of r coming from
the z uncertainty. This improvement alone is insufficient for summing
interaction orders.

## FOP2. Exact form of a general normalized word

Number interactions backward from the terminal time: interaction 1 is
the latest and interaction r is the earliest. Let h be the gap from
terminal time t to interaction 1, and k_j the gap from interaction j
to interaction j+1, 1<=j<=r-1. On the spatial shell |xi|~R, put

    xi=R e,       z=h R^(sigma/p),
    tau_j=k_j R^(sigma/p),
    ntilde_j=n_j/R,       mtilde_j=m_j/R^(1/p).

After interaction j, the spatial frequency divided by R is

    e+N_j,       N_j=sum_(i<=j) ntilde_i.

Its velocity frequency divided by R^(1/p), at the start of the next
flight, is EXACTLY

    (z+C_j)e+M_j,
    C_j=sum_(i<j) tau_i,
    M_j=sum_(i<=j) mtilde_i+sum_(i<j) tau_i N_i.        (FOP2)

Thus C_j,M_j,N_j are fixed when the next duration tau_j and its terminal
mark w_(j+1) are integrated. They may depend arbitrarily on the complete
already chosen later word. The actual coefficient at that next interaction
is allowed to depend on its time and its mark as in BCS/ODP.

The earliest free-before velocity frequency has coefficient exactly xi
with respect to h, regardless of all intermediate shifts. Its spatial
frequency is xi+sum_i n_i. These two facts preserve SPK's h-line and
translated-xi localization without any sparse support condition.

## FOP3. Earliest interaction bounded away from initial time

Assume first that the earliest interaction time is at least delta>0.
The squared free-before factor has coercivity

    exp[-c_delta(|xi+sum n_i|^sigma+|eta_earliest|^sigma)].

Reserve part of the outer damping to extract
min(|w1|^2 R^(2/p),1). The velocity line integral in h gives R^(-1)
exactly as in SPK3, and the translated spatial exponential integrates
to a constant. Split the remaining outer exp(-c z^p) among the r-1
middle flights and use sup of a product <= product of suprema. The
resulting fixed-word shell kernel is bounded by

    C_delta R^(-1) min(|w1|^2 R^(2/p),1)
        product_(j=1,...,r-1)
          S_(lambda,C_j)(tau_j,R^(1/p)w_(j+1);M_j,N_j),

where lambda can be chosen c/(r-1), after harmless adjustment if it
exceeds one. For r=1 the product is empty.

Now integrate from the innermost interaction outward. The earliest
frequency shift enters only the already removed free-before factors;
its variation measure therefore costs epsilon. With all later variables
fixed, integrate the final flight duration and its mark using FOP1.
That estimate is uniform in the fixed M_(r-1),N_(r-1). The preceding
frequency shift can then also be removed by its variation budget, and
the procedure repeats.

The clock/mark scaling cancels at EVERY step:

    dk_j=R^(-sigma/p)dtau_j,
    nu(dw_(j+1))=R^(sigma/p)nu(d(R^(1/p)w_(j+1))).

Every duration is at most b R^(sigma/p). In the original ordered domain
each C_j is also at most b R^(sigma/p). If one extends individual upper
limits during positive integration, C_j is still at most
(r-1)b R^(sigma/p); the extra log r is included in the fixed-order
constant. Thus FOP1 yields a cost at most

    C_r(1+log R)^(r-1)

for all middle flights. All intermediate shifts have been integrated
in their valid conditional order. In particular, none of the supremum
estimates allows a later packet frequency to be reselected as a function
of the next integration time or next mark.

For the remaining outer mark, the exact stable radial scaling gives

    integral nu(dw1) min(|w1|^2 R^(2/p),1)=C R^(sigma/p).

Consequently the positive late-earliest word kernel on a dyadic shell
is bounded by

    C_(r,delta) epsilon^r R^(-1/p)(1+log R)^(r-1).     (FOP3)

Multiplying by the Jensen word-mass factor q^r gives the corresponding
squared Fourier bound for T^r F0 in this part of the time simplex.

## FOP4. Early earliest time and a long intervening flight

Choose delta=a/(r+1). The r+1 free-flight lengths, including the free
time before the earliest interaction, sum to t>=a. At least one length
is at least delta. If the earliest free time is that long, FOP3 applies.
If the outer terminal flight is that long, its exp(-c_delta|xi|^sigma)
damping and the remaining finite-word hazard contraction pay the entire
word and give faster shell decay.

Otherwise a middle flight after j interactions, 1<=j<=r-1, has length
at least delta. Reserve half its damping. Affine coercivity turns that
half into

    exp[-c_(delta,b)(|X_j|^sigma+|A_j|^sigma)],

independent of the remaining length of this flight. The deeper r-j-1
interactions have positive measure mass at most q^(r-j-1), after their
payoff is bounded by one. The first deeper interaction is then integrated
using its variation budget and the OTHER half of the long-flight damping:
its full mark/time hazard integral is at most 2epsilon/a0=2q. The fact
that 2q might exceed one is harmless; only a fixed finite word is involved.

This leaves a j-interaction prefix with the displayed coercive terminal
payoff at its earliest end. FOP3's geometry applies to that prefix without
requiring the payoff to be an actual free evolution. Its shell cost is
R^(-1/p)(1+log R)^(j-1), with constants depending on delta. Summing the
finitely many possible long-flight locations proves the same fixed-order
shell form as FOP3, with a larger C_r. Time restrictions identifying a
long flight are dropped only after the nonnegative reserved bound is in
place.

The bounded-frequency region |xi|<=1 is finite by the complete finite-word
hazard bound and bounded terminal time; it requires no dyadic argument.

## FOP5. Candidate finite-order conclusion and the remaining growth problem

For each fixed positive integer r, the preceding estimates give

    integral_a^b dt integral_(R<=|xi|<=2R)
           |T^r F0(t,xi,0)|^2 dxi
      <=C_(r,a,b,d,sigma,a0) q^r epsilon^r
                                R^(-1/p)(1+log R)^(r-1),
    R>=1.                                               (FOP4)

The norm on |xi|<=1 is uniformly finite as well. Hence every FIXED
interaction order has spatial L2 occupation uniformly over the full
per-mark Fourier-variation class, with arbitrary dense packet supports,
arbitrary velocity frequencies, and arbitrary initial phase probability.
The shell estimate also implies fixed-order spacetime H^s_x control for
every s<1/[2(1+sigma)], with the usual Fourier convention.

The constants depend on r. Even the final dyadic shell sum of
R^(-1/p)(1+log R)^(r-1) has factorial-type growth in r. No factorial
denominator follows merely from the time simplex: at fixed r and large
T, each normalized duration can independently range in [1,T/r], already
giving a logarithmic-volume factor comparable to (log T)^(r-1).
Thus this proof does NOT imply summability of the full Neumann series
for q<1, nor for any proposed fixed small epsilon without a separate
growth estimate. Cancellations, a stronger ordered estimate, or another
function space would be additional arguments.

The single-flight logarithm cannot be removed from this supremum lemma.
In d=1 fix e=1, N=-1, M=-1, C=0 and, for each tau>=1, take
z=1+tau^(-1/sigma). The affine velocity is then the constant
tau^(-1/sigma), so its integrated sigma-power is exactly one; the outer
z^p penalty is also uniformly bounded. Therefore

    S_(lambda,0)(tau,w;-1,-1)
                       >=c min(tau^(-2/sigma)|w|^2,1),
    integral nu(dw) S_(lambda,0)>=c/tau.

Thus its time integral really grows like log T. This only concerns the
uniform geometric supremum used in the proof; it does not prove matching
growth of the original T^r L2 norms, where the shared Fourier variables
and coefficient-measure constraints remain present.
