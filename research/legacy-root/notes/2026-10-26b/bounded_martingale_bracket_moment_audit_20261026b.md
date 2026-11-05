# Bounded martingale bracket moments: reconstruction and extension

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `posterior_energy_moments_and_control_rate_20261026b.md`
(PEM), Git blob `5e494cdde8a2e303602f995abfa8845ec2e9e9de`.
The complete CPR and PFG sources were also read. This is an inherited-context
review; the reviewer independently supplied the predictable-product proof
below after the parent proposed the bounded-martingale moment question.

Verdict: **NO_GAP_FOUND in PEM's scoped auxiliary claims**. The source
PFG supplies its bounded stopped predictor and actual jump representative.
The full kinetic Holder target and the common spatial-occupation lower
bound remain open. Finite controlled-law transfer was already established
in older likelihood and CPR notes; this note does not claim otherwise.

## BM1. A direct proof including predictable bracket jumps

Let F be a cadlag martingale with values in [0,1], on a usual filtration,
and let A=<F> start at zero. Put

    V=F(1-F),  b=1/4,  v=E V_0.

Then 0<=V<=b and, as semimartingales,

    dV=(1-2F_-) dF-d[F].                           (BM1.1)

For every integer n>=1,

    E A_T^n <= n! b^(n-1) v.                       (BM1.2)

Here v<=E F_0, so the deficit factor is linear. For n=1, (BM1.1)
gives EA_T=v-EV_T<=v. For n>=2, use the product A^(n-1)V.
The right-endpoint process A_t^(n-1) is predictable because A is
predictable. The product rule, including its jump cross term, gives

    E[A_T^(n-1)V_T]
      =E int_0^T V_(t-) d(A_t^(n-1))
         -E int_0^T A_t^(n-1) dA_t.                (BM1.3)

The stochastic integral has expectation zero after localization, and
the predictable compensator identity replaces d[F] by dA with this
predictable integrand. Since V_-<=b and V_T>=0,

    E int_0^T A_t^(n-1)dA_t <= b E A_T^(n-1).

For any increasing cadlag path A starting at zero, its right-endpoint
Stieltjes sum dominates the ordinary integral of a nondecreasing function:

    int_0^T A_t^(n-1)dA_t >= A_T^n/n.

This proves the factorial recursion. Localization can be made explicit:
every jump of the predictable bracket occurs at a predictable stopping
time and satisfies

    Delta A_t=E[(Delta F_t)^2 | F_(t-)]
             =Var(F_t | F_(t-))<=b.

Stop on first reaching level m. The stopped bracket is bounded by m+b,
so every product and martingale integral above is integrable. Apply the
recursion to the stopped martingale, then let m increase and use monotone
convergence. The same argument applies at a finite deterministic horizon
without any continuity assumption on A.

## BM2. Exponential estimate and real moments

For 0<theta<1/b, use instead the product exp(theta A)V. Its expectation
satisfies

    E[e^(theta A_T)V_T]
      =v+E int V_- d(e^(theta A))
          -E int e^(theta A_t)dA_t.

At a continuous increase of A, the last Stieltjes integrand is exactly
d(e^(theta A))/theta. At a jump of size a>=0 it dominates that quantity,
because theta a>=1-e^(-theta a). Therefore

    E[e^(theta A_T)V_T]
       +(1/theta-b) E[e^(theta A_T)-1] <= v,

and hence

    E[e^(theta A_T)-1] <= theta v/(1-b theta).      (BM2.1)

Localization and Fatou justify the unstopped inequality. This also follows
by summing (BM1.2). In particular,

    P(A_T>x) <= min(1, theta v/
                        ((1-b theta)(e^(theta x)-1)))

for x>0 and theta in (0,1/b). Taking theta=1/(2b) exhibits an exponential
tail with a linear v prefactor. For p>1 and n=ceil(p), x^p<=x+x^n yields

    E A_T^p <= [1+n! b^(n-1)] v.

The p-th root of this bracket is O(p). The dependence cannot generally
be improved to v^p: continuous gambler's-ruin martingales started near an
endpoint have rare paths with order-one bracket, with probability of
the same order as their initial endpoint deficit.

## BM3. Application to PEM and its likelihood constants

For PFG's F=|I-h_r(W_r)|, the same bracket is that of h_r(W_r).
The original interior energy A_int is dominated pathwise by the full
predictable bracket: compensate the actual interior squared jumps and
retain all other nonnegative predictable quadratic variation. Thus the
preceding moment and exponential bounds apply to A_int. PEM instead
proves its moments directly from the stopping-time conditional future
bound. Its A_int is absolutely continuous in physical time, so conditional
projection is ordinary conditional Fubini against a predictable density;
this avoids any unproved projection against a singular random measure.

For a terminal likelihood L and b_0>1, Holder with
p=b_0/(b_0-1) gives

    E_Q A_int <= ||L||_(b_0) [C_p epsilon]^(1/p).

This transfers the original-kernel path functional. It does not identify
it with the controlled process's own martingale bracket.

For a marked original channel qH and predictable added ratio theta in
[0,r_*], the logarithmic likelihood is correctly

    log L=int log(1+theta)dN-int q theta H du dt.

Raising to b_0 and compensating the exponential martingale leaves the
nonnegative predictable compensator
q[(1+theta)^b_0-1-b_0 theta]. This function is increasing for theta>=0,
so its integral is bounded by qT[(1+r_*)^b_0-1-b_0 r_*]. The bounded
finite-rate intensities give true likelihoods. Death is handled by zero
added rate and may retain ghost original proposals. Label dependence of
the predictable control is allowed because I belongs to the filtration.

Finally, with L_0=log(1/epsilon), qT=mu fixed,
gamma T=a L_0/log L_0, and b_0=1+c/log L_0, the logarithm of the energy
bound has leading coefficient a(e^c-1)-c multiplying L_0/log L_0.
The moment prefactor contributes only O(loglog L_0). Its minimum for
0<a<1 is at c=log(1/a), giving coefficient
1-a+log a=-(a-1-log a)<0, exactly as in PEM. These estimates alone give
no time-visible spatial overlap or total-variation diffusion limit.
