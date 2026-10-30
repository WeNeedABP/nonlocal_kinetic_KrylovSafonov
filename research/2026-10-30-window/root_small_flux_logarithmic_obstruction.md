# A quantitative small-flux obstruction from overlap and logarithmic separation

Date: 2026-10-30. Author: /root.
Status: complete auxiliary transport calculation; independent audit requested.
It quantifies SST's zero-flux mechanism. No small-flux reduction of the
original sharp family is asserted.

## SFO1. Exact finite-measure statement

Let mu_i(t), i=0,1, be narrowly continuous finite nonnegative measures on
R^d, 0<=t<=T, with constant masses p_i and finite first moments. Assume
there are vector measures j_i=dt j_i(t) with

    partial_t mu_i + div_x j_i=0,
    A=sum_i integral_0^T |j_i(t)|(R^d)dt < infinity.       (SFO1.1)

Set the normalized spacetime priors and time averages

    M_i(dt,dx)=T^(-1)dt mu_i(t,dx),
    bar_mu_i=T^(-1)integral_0^T mu_i(t)dt.

Suppose the overlap measure bar_mu_0 wedge bar_mu_1 has mass at least m>0.
Let eta_i<=M_i be finite good priors, and put

    b=sum_i (M_i-eta_i)(all),       n=m-b>0.              (SFO1.2)

Assume EVERY partial coupling Pi of eta_0,eta_1 obeys

    integral log^+(1/(|t-s|+|x-y|))dPi<=K<infinity.       (SFO1.3)

Then

    A >= n exp(-K/n).                                    (SFO1.4)

If only a coupling construction with cost <=C A is available, the same
argument gives A>=(n/C)exp(-K/n). In particular A=0 is impossible.
The log length is measured in the same fixed units as (SFO1.3).

## SFO2. From the continuity equation to averaged transport

For all s,t the Kantorovich--Rubinstein formula and the continuity
identity give

    W1(mu_i(s),mu_i(t))<=integral_(min(s,t))^(max(s,t)) |j_i(r)|dr.
                                                               (SFO2.1)

Here W1 is the mass-p_i transportation cost, without normalizing by p_i.
One can first use bounded smooth 1-Lipschitz tests, integrate the weak
identity, and then pass by truncation and the first-moment hypothesis.
The estimate is valid for the continuous representatives of the curves.
In particular, convexity in one marginal gives

    W1(mu_i(t),bar_mu_i)
       <=T^(-1)integral_0^T W1(mu_i(t),mu_i(s))ds.

Integrating in t against dt/T and interchanging the three nonnegative
integrals gives the sharper bound

    T^(-1)integral_0^T W1(mu_i(t),bar_mu_i)dt
       <= integral_0^T [2r(T-r)/T^2]|j_i(r)|dr
       <= (1/2)integral_0^T |j_i(r)|dr.                (SFO2.2)

No differentiability of densities or velocity fields is used.

## SFO3. Lifting one common spatial submeasure to equal-time pairs

Choose a measure q<=bar_mu_0,bar_mu_1 of mass exactly m. For each i and
a.e. t choose an optimal plan from bar_mu_i to mu_i(t), and disintegrate
it over bar_mu_i. The choices can be made measurably in t: the sets of
optimal plans are nonempty compact on bounded-cost tight sublevels and
have a Borel graph; alternatively measurable epsilon-optimal choices
suffice, followed by epsilon down to zero. Restrict the first marginal
to q, then glue the two conditional kernels over that same point y.
This gives a partial coupling pi_t of mu_0(t),mu_1(t), of mass m, with

    integral |x_0-x_1|dpi_t
       <=W1(bar_mu_0,mu_0(t))+W1(bar_mu_1,mu_1(t)).      (SFO3.1)

Thus Pi=(dt/T)pi_t, with both time coordinates equal to t, is a partial
coupling of M_0,M_1 of mass m. By (SFO2.2),

    integral (|t-s|+|x-y|)dPi <= A/2.                  (SFO3.2)

It is enough below to retain the weaker upper bound A. A direct proof
avoiding a selection theorem can discretize physical time, use finitely
many plans, and pass weakly, paying the finite first moments; the stated
measurable construction records the simplest exact interface.

## SFO4. Removing the bad marginals and applying Jensen

Let f_i=deta_i/dM_i in [0,1]. Replace Pi by the submeasure

    dPi_good=f_0(t,x)f_1(s,y)dPi.

Its marginals are <=eta_i. Since 1-f_0 f_1<=(1-f_0)+(1-f_1), and the
marginals of Pi are <=M_i, its mass is at least m-b=n. Its nonnegative
distance cost is still <=A. If its mass is larger than n, multiply it
by n/Pi_good(all); call the resulting mass-n plan Q. This cannot increase
the cost. The function ell ->log^+(1/ell) is convex on (0,infinity),
with value +infinity at zero. Jensen for Q/n gives

    K >= integral log^+(1/ell)dQ
      >= n log^+(n / integral ell dQ)
      >= n log^+(n/A).                                (SFO4.1)

If A<n this rearranges to (SFO1.4). If A>=n the same conclusion is
immediate because exp(-K/n)<=1. If A=0, Q is diagonal and its logarithmic
cost is infinite, also proving the exclusion directly.

## SFO5. Exact relation to the actual sharp law

In one dimension, if the immutable bit is spatially readable,
I=chi(t,X_t), the original tagged currents satisfy j_i=chi_i j, where
j is the untagged position current. Therefore

    |j_0|+|j_1|=|j|                                      (SFO5.1)

as measures, provided the local absolute velocity flux is integrable.
SST2 proves that local integrability for every stable order without
initial moment assumptions. The GLOBAL first-moment/flux hypotheses of
SFO1 hold, for example, on a finite horizon for the original process
when sigma>1 and the initial phase has finite first moments. They are
not silently inferred for sigma<=1 or for a merely local application.
A local version needs its spatial cutoff leakage to be paid explicitly.

UTM gives a common positive Lebesgue lower bound on the time averages
of BOTH tagged spatial laws after conditioning on their initial bit and
on a compact initial phase set of positive mass. On any fixed bounded
spatial interval this supplies a number m>0 in SFO1. This m can be tiny,
but is fixed independently of any prospective small-flux sequence whose
initial compact masses and structural constants are uniform.

GJL controls the receiver prior

    nu_i=E[W_t h(V_t)1_(I=i)delta_(X_t)]dt,
    W=2^(-N), h>0 continuous.

For fixed R,N0, define good priors

    eta_i(dt,dx)=T^(-1)E[1_(I=i)1_(|V_t|<=R,N_t<=N0)
                                       delta_(X_t)]dt.

Then eta_i<=M_i and eta_i<=T^(-1)2^(N0)/min_(|v|<=R)h(v) times nu_i.
Hence their ALL-partial-coupling log bound follows from GJL by scaling
both marginals and the coupling by that same domination constant.
Tightness of velocity and the bounded selected-jump rate let R,N0 be
chosen so that b<m. For a sequence, those choices must use uniform
compact containment/tail estimates; mere pointwise positivity of W h
would not give a uniform K. No conditioning on a future event is used
to alter the actual equation here: eta_i are only observation subpriors.

Consequently the actual law with the retained sharp-field log budget
cannot have an arbitrarily small TOTAL VARIATION of its spatial current
while these overlap, good-mass and moment parameters remain uniform.
This is a quantitative version of SST's exact zero-current contradiction.
It does NOT show that the required current becomes small after averaging,
rescaling, adding an environment, or changing coordinates. Averaging
signed currents can cancel them while simultaneously erasing the decoder;
SFO's same-time log prior must survive the proposed reduction.

## Exact sources and remaining gate

- SST: scalar_spatial_stationarity_tag_exclusion.md,
  e7baf3a2c1aef98b9fd8e0e8624d68b7a621b5d4, especially SST2--5.
- UTM: scalar_uniform_time_erased_minorization.md,
  0e5f43bceb9c9a246216dde257a026596339b993.
- GJL: root_geometric_receiver_joint_log_budget.md,
  6a6707730669b4225b9526c097bc0bf1215f659c.

The transport/gluing calculation is self-contained apart from elementary
finite-mass W1 duality and measurable disintegration. An actual sharp-law
reduction with small current and preserved good-prior constants would
close this branch; it has not been obtained.
