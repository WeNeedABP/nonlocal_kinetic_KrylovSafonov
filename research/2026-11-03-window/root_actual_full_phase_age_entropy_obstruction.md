# Fine source-age entropy is unbounded on actual full-row laws without the whole graph

Date: 3 November 2026. Author: `/root`.
Status: new auxiliary countertest; independent audit requested.
This is an actual-law consequence of IM and CSI with ONE fixed smooth
initial density and ONE fixed broad genuine source. It refutes an
unrestricted fine PHASE age-entropy bound. It does not refute the
whole-graph RBE gate, a spatial age bound, or the target Holder estimate.

## AEO1. Exact statement and the distinction being tested

Fix scalar dimension, 0<sigma<2, strict contrast 0<lambda<Lambda, and
0<t0<T. Fix one smooth compactly supported phase probability density
f0(x,v). Fix B>0 and j0>0 so small that

    j_B(w)=j0 1_(|w|<B) <= (lambda/4)|w|^(-1-sigma).

Write lambda_B=2Bj0 and Gamma_B(dw)=1_(|w|<B)dw/(2B).
There are time- and position-independent increment-even rows K_N,
all with the SAME full stable lower/upper constants lambda,Lambda,
their actual pure-jump kinetic laws P_N started from this same f0,
and ages h_N decreasing to zero, such that the following holds.

Mark the fixed channel j_B as an actual disjoint component of each
original row. Start its exponential age at zero:

    T_h(t)=h^(-1) sum_(broad source tau<=t) exp[-(t-tau)/h],
    mu_(N,t)=Law_(P_N)(X_t,V_t),
    n_(N,h,t)=E_(P_N)[T_h(t) delta_(X_t,V_t)],
    a_(N,h,t)=dn_(N,h,t)/dmu_(N,t).

The Radon--Nikodym derivative exists because both measures use the
SAME actual paths. Put m_(h,t)=1-exp(-t/h). Then mass(n)=lambda_B m,
and the centered fine phase entropy satisfies, uniformly on [t0,T],

    H_phase(N,h_N,t)
       := integral [a log(a/lambda_B)-a+lambda_B] dmu_(N,t)
       >= lambda_B (1-o(1)) log N - C lambda_B.       (AEO1)

Here o(1) is uniform in t. In particular no structural O(1) bound
for this fine phase entropy can follow from the actual full row,
fixed source, fixed smooth initial data and positive time buffer alone.
The assertion concerns a family of admissible laws and ages. It does
not claim logarithmic sharpness as a function of 1/h_N.

The same conclusion holds for the uncentered psi entropy,
psi(a)=(1+a)log(1+a)-a, up to an additive constant depending only on
lambda_B, because the age mass is uniformly bounded. Each individual
entropy is finite: conditional Jensen and the finite Poisson second
moment of T_h suffice. Thus (AEO1) is not a subtraction of infinities.

## AEO2. The exact inherited circle concentration

Use IM2 and its audited finite-shell construction, in the version
reconstructed in CSI2--3. For every sufficiently large integer N,
choose a finite integer frequency list and a smooth periodic row

    k_N(y,z)=a0+eta sum_(j=1)^N
                 1_(1/n_j<=|z|<2/n_j) cos(n_j y),
    a0=(lambda+Lambda)/2, eta=(Lambda-lambda)/2.

Its full real row is k_N(y,z)|z|^(-1-sigma), and its circle projection
on R/(2pi Z) has a smooth invariant probability pi_N. There is a fixed
m_*>0 and a set E_N with

    Haar(E_N)<=A/N,       pi_N(E_N)>=1-A'/N,          (AEO2)

where A=2/m_*^2 and A'=36/m_*^2 are independent of N.
Specifically IM takes E_N={S_N>m_*/2}, where S_N is a nonconstant finite
trigonometric polynomial. Its level boundary is a finite set: a
nonzero trigonometric polynomial has only finitely many zeros on the
circle. Since both Haar and pi_N have densities, replacing E_N by
its compact closure F_N preserves (AEO2).

For each fixed N, choose a circle distance delta_N>0, less than one,
such that its closed delta_N-neighborhood obeys

    Haar((F_N)_(delta_N)) <= (A+1)/N.                (AEO3)

This follows from continuity from above for the decreasing compact
neighborhoods of F_N. No uniform lower bound for delta_N is asserted.

The unchanged even row has a uniform destination-reset component on
the circle, as CSI3 proves from real marks in [2pi,4pi). Its rate is

    gamma=2pi a0(4pi)^(-1-sigma)>0.

Coupling through its first uniform reset gives, from ANY initial law,

    TV(nu P_t^N,pi_N)<=exp(-gamma t).                (AEO4)

This is the sup-event TV convention. The finite-shell interlacing
construction provides the literal real process and a common future
after the reset. No initial invariant law is used below.

## AEO3. A period compatible with the SAME fixed broad channel

Choose an integer M_N increasing sufficiently fast and set

    ell_N=B/(pi M_N),       L_N=2pi ell_N=2B/M_N.

Choose M_N so that

    exp[-gamma ell_N^(-sigma)t0] <= 1/N.             (AEO5)

Define the actual physical row

    K_N(v,v+w)=k_N(v/ell_N,w/ell_N)|w|^(-1-sigma).

It is even in w and satisfies precisely the fixed original lower and
upper bounds. Its circle coordinate Y_t=V_t/ell_N modulo 2pi has the
previous dynamics sped up by ell_N^(-sigma). Therefore, for every
t in [t0,T], regardless of the chosen common initial law,

    P_N(Y_t outside F_N) <= (A'+1)/N.                (AEO6)

The special period choice also makes a fixed genuine broad jump exactly
uniform on the circle: if w has the FIXED law Gamma_B, then
(v+w)/ell_N modulo 2pi is Haar for EVERY incoming v. Indeed [-B,B]
contains exactly M_N periods of length L_N. Neither B nor lambda_B
changes with N.

The broad channel is inserted by actual thinning of the existing row,
not by changing that row. Its deterministic marked compensator is
lambda_B dt Gamma_B(dw). The residual and broad components together
are exactly the original even law, including all of its stable tails.

## AEO4. Actual recent-source cohorts stay close to their uniform POSTlaw

Let nu_(N,h,t)=n_(N,h,t)/(lambda_B m_(h,t)). Use the actual source
disintegration of ACE2: at source time s=t-u its PREhistory has the
original deterministic-time history law, its actual mark has law
Gamma_B, and its future is the ORIGINAL source POSTfuture. The
normalized lag density is h^(-1)exp(-u/h)/m_(h,t), 0<u<t.

At the true source POSTstate, Y_s is Haar by AEO3, after averaging its
actual mark. This does NOT assert independence of the POSTfuture.
For the original pure-jump upper row the actual stopping-time maximal
estimate gives, uniformly over every true source POSThistory,

    P(sup_(0<=r<=u)|V_(s+r)-V_s|>ell_N delta_N
          | source POSThistory)
             <= C u (ell_N delta_N)^(-sigma).       (AEO7)

The right side may be capped by one. This is the ordinary even
small/large-jump estimate; the full unchanged future row is used.
If Y_t lies in F_N and the displayed displacement event fails, then
Y_s lies in (F_N)_(delta_N). Thus each actual lag-u source cohort has

    P(Y_t in F_N | lag u, averaged actual source record)
       <= (A+1)/N+C u(ell_N delta_N)^(-sigma).       (AEO8)

This argument uses only the unconditional Haar POSTlaw and the uniform
conditional maximal bound. It never conditions the old compensator on
a terminal event or replaces the future by a ballistic path.

Mixing (AEO8) with the actual exponential lag gives

    nu_(N,h,t){Y in F_N}
       <= (A+1)/N
          + C h/[m_(h,t)(ell_N delta_N)^sigma].     (AEO9)

Choose h_N>0 decreasing to zero, AFTER N, its frequency list, delta_N
and ell_N have been fixed, so that

    exp(-t0/h_N)<=1/N,
    C h_N/(ell_N delta_N)^sigma <=1/N.              (AEO10)

This is possible without changing the source or the original row bounds.
For all large N, m_(h_N,t)>=1-1/N and (AEO9) gives, uniformly in t,

    nu_(N,h_N,t){Y outside F_N} >=1-(A+3)/N.         (AEO11)

The ordinary law and the actual recent-source law therefore put nearly
opposite probabilities on the SAME measurable circle event. Both remain
derived from one and the same full physical process at each N.

## AEO5. Binary data processing yields the entropy lower bound

Let q_N(t)=mu_(N,t){Y outside F_N} and
p_N(t)=nu_(N,h_N,t){Y outside F_N}. The observation here is just the
measurable binary event in the true terminal velocity, not an imposed
receiving value. Relative-entropy data processing gives

    KL(nu_(N,h_N,t)||mu_(N,t))
       >= p_N log(p_N/q_N)
                  +(1-p_N)log[(1-p_N)/(1-q_N)]
       >= p_N log(1/q_N)-log 2
       >= [1-(A+3)/N]log[N/(A'+1)]-log 2.            (AEO12)

If q_N=0, absolute continuity of the actual age measure would force
p_N=0, contrary to AEO11; thus this exceptional case cannot occur for
the large N under consideration. The expression has the usual extended
entropy meaning even without this observation.

Exact mass bookkeeping, as in ACE9, gives

    H_phase=lambda_B m KL(nu||mu)
               +lambda_B[m log m-m+1].             (AEO13)

The last term is nonnegative, and m>=1-1/N. Equations AEO12--13 prove
AEO1 uniformly on the entire fixed positive-time buffer.

## AEO6. What this actual construction does and does not rule out

All laws start from the SAME smooth compactly supported f0. Each finite
shell model has a phase density by CSI6's literal interlacing argument.
The source rate, radius, contrast, order and time buffer stay fixed.
No selected terminal law, different control field for two colors,
unpaid future resampling, or abstract base-moment calibration is used.

There is no whole-monokinetic-graph premise in this example. In fact its
phase density precludes concentration on a single velocity graph over
time-position. Consequently phase posterior age is not identified with
the spatial posterior age required by the RBE/EOS graph route.

The ordinary spatial marginals can remain uniformly bounded: since the
row is position independent, conditional on V0 and the velocity future,
X_t is a translate of X0. Hence

    ||density(X_t)||_infinity
       <= integral sup_x f0(x,v) dv,

uniformly in N and t. This estimate does not assert a bound on the fine
SPATIAL age entropy, but confirms that the constructed concentration
and entropy separation are carried by the velocity coordinate.

The construction is compatible with ACE's coarse spatial entropy
bounds, with the linear-age signed-current comparison, and with the
known backward regularity for position-independent kernels. It gives
no classical backward solution violating the research target.

To prove the whole-graph receiving-log gate, one must therefore use
its actual phase/transport/graph structure. An unrestricted O(1) fine
phase entropy bound cannot replace that step. No quantitative relation
between log N and log(1/h_N) is proved or needed for this conclusion.

## Exact sources and provenance

* IM: `../../invariant_measure_probe.md`,
  f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676; IM2, its exact sets and
  finite-frequency quantifiers, and the reset construction read.
* Its inherited audit: `../../invariant_audit.md`,
  eabd7c4f40e1f9c015df9efc548ffc3e8a087607; this does not itself audit AEO.
* CSI: `alternative_common_start_phase_density_obstruction.md`,
  bea4f5ad4d49885a09fdae9fb51b3c94de65084d; read completely.
* ACE: `root_physical_age_coarse_entropy_from_source_coupling.md`,
  09a30699710e351de160326ddc26c66e71ca1350; the true source cohort,
  pure-jump convention and exact mass identity are retained.

The compatible shrinking periods, fixed-source uniform circle POSTlaw,
actual short-lag maximal estimate and binary entropy lower bound are the
new argument above. This note does not promote the inherited graph route
from conditional to checked.
