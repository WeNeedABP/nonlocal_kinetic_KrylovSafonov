# Positive velocity fibers for the killed SCI law

Date: 2026-10-26. Author: `/root`.
Status: complete auxiliary proof; separate review requested. This is
a positivity/version interface, not a uniform density or Holder bound.

## KPF1. Statement and geometry

Use forward coordinates Z=(Y,V), Y'=V, and the full-baseline SCI kernel

    K_epsilon=[lambda+(k-lambda)1_(|w|>=epsilon)]|w|^(-d-sigma),

with 0<sigma<2, lambda<=k<=Lambda, and increment-even k. Its global
extension is independent of the initial label and exit flags. Fix the
individual consistency parameter epsilon>0. The process is the additive
lambda-stable baseline plus finitely many independent residual PROPOSALS
with Borel acceptance, exactly as SCI.

Start from (y_i,v_i) with v_i in B_R. Kill at the first velocity exit
rho_R from B_R. At every t>0, the live subprobability law has a Lebesgue
density, strictly positive almost everywhere on

    Omega_i(t)=(y_i+t B_R) times B_R,                      (KPF1.1)

and zero outside that set up to null sets. For a finite mixture of
positive-weight initial atoms, replace Omega_i(t) by their union.
In particular the positive region has COMPLETE velocity fibers B_R.
No uniform lower-density constant as epsilon varies is asserted.

If all starting positions have spatial margin b and R T<b, spatial exit
cannot occur before velocity exit or time T. The actual endpoint position
at a velocity-exit jump is also in the physical domain, since positions
are continuous. Initial physical time and T are chosen inside the
classical time interval. This supplies the local solution geometry.

## KPF2. Absolute continuity and the support bound

The unrestricted SCI phase law has a density at every positive time:
condition on the finite proposed-event schedule, including REJECTED
events, and use the positive-length additive kinetic interval after its
last proposed time. The killed law is a submeasure, hence also has a
density. On t<rho_R, V_s is in B_R before t, and therefore

    |Y_t-y_i|<=integral_0^t |V_s|ds<Rt,    V_t in B_R.

The strict integral inequality follows since R-|V_s| is positive almost
everywhere on an interval of positive length. Boundaries are Lebesgue
null in any event. This proves the support assertion.

## KPF3. A finite additive channel and positive small-noise probability

Consider first only the additive lambda-stable baseline. Put D=4R and
choose c>0 so that the even finite density p(w)=c 1_(|w|<D) satisfies

    p(w)<=lambda |w|^(-d-sigma)/2.

Split the baseline into independent compound Poisson noise of density p
and a remaining additive process L with even density lambda nu-p.
The symmetric compensation drift is zero. For every fixed t,eta>0,

    P(sup_(s<=t)|L_s|<eta)>0.                             (KPF3.1)

Indeed, take a small increment threshold a. The compensated |w|<=a
part has expected bracket at most C t a^(2-sigma). Choose a so small
that Doob's inequality leaves positive probability of supremum <eta.
Independently suppress all |w|>a jumps; that is a finite-rate event of
positive probability. Evenness makes the removed finite compensation
drift zero. This argument covers sigma>=1 and uses no tail first moment.

## KPF4. Two jump controls give an endpoint density

Fix (y_*,v_*) in Omega_i(t). Choose 0<a<b<t with a and t-b sufficiently
small that

    w_*=[y_*-y_i-a v_i-(t-b)v_*]/(b-a)

belongs to B_R. The deterministic three-plateau velocity path
v_i,w_*,v_* then stays strictly inside B_R. Its two jump increments have
norm <2R<D. A zero increment causes no problem: the RESERVED FINITE
density p is positive around zero too.

Choose disjoint small time intervals I_1 around a and I_2 around b,
a small target neighborhood U of (y_*,v_*), and eta>0 sufficiently
small. Uniformly for r_1 in I_1, r_2 in I_2, any noise path l with
sup|l|<eta, and (y,v) in U, solve

    v=v_i+j_1+j_2+l_t,
    y=y_i+t v_i+(t-r_1)j_1+(t-r_2)j_2+integral_0^t l_s ds.

The inverse linear map is continuous and has determinant of absolute
value (r_2-r_1)^d. By the strict original margins, the solutions j_1,j_2
are in B_D and the entire resulting velocity path stays inside B_R:
before, between and after the selected jumps its velocities remain
close to v_i,w_*,v_* respectively.

Require exactly one p-channel jump in I_1, exactly one in I_2 and no
other p-channel jump before t. Independently require KPF3.1.
Conditional on the two times and the remaining noise path, the two
jump increments have a product Lebesgue density uniformly positive
on the required increments. The invertible endpoint map gives a
positive lower density on U, and all these paths are alive at t.
Integration over the two time intervals and the small-noise event
therefore gives a positive killed additive density on U.

A countable neighborhood cover proves positivity throughout Omega_i(t)
in the almost-everywhere sense. Finally require no residual SCI
PROPOSALS before t. This independent event has probability
exp(-mu_epsilon t)>0 and leaves the exact additive baseline. The killed
SCI law dominates that positive multiple of the killed additive law.
This proves KPF1.1 for the stated arbitrary measurable coefficients.

## KPF5. Receiving absolute continuity and right continuity

Let p_t be a finite mixture as in KPF1. A finite directional-clock
annulus has a velocity endpoint density. Restrict its endpoint channel
M_(A,t)^live to post-jump velocities in B_R. Then

    (M_(A,t)^live)^*p_t << p_t.                           (KPF5.1)

Indeed the new measure has a phase Lebesgue density, keeps the same
position and stays inside B_R in velocity. Its support lies in the same
union of spatial balls times B_R, where p_t is positive almost everywhere.
The same assertion holds for any attached bounded source weight.
There is no quantitative Radon--Nikodym bound.

The killed SCI transitions are strongly continuous on fixed L1 inputs
supported in the live region, uniformly in the absolute starting time
as the elapsed time d decreases to zero. Couple with the unrestricted
transition until exit. At an input velocity at distance a>0 from the
boundary, the original symmetric stable maximal estimate gives
short-time exit probability <=C d a^(-sigma). Dominated convergence
against a fixed L1 input makes the lost mass tend to zero.
The unrestricted L1 continuity follows from the additive semigroup and
its bounded finite-proposal perturbation. Combining the two assertions
proves killed continuity. The normalized no-event background obtained
by suppressing a finite clock annulus differs in L1 operator norm by
O(d), so it has the same continuity.

Consequently live p_(r+d),q_(r+d) converge to p_r,q_r in L1 from the
right, and their bounded posterior ratios converge in p_r-measure.
Together with KPF5.1 this supplies the required receiving version and
limit interface for an interior stopped-posterior energy calculation.
No positivity on the absorbing exit component is used or asserted.

The lemma does not prove spatial overlap, a uniform projected-density
estimate, or target Holder regularity.
