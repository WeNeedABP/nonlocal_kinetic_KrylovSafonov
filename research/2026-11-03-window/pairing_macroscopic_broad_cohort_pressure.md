# Macroscopic pressure carried by a small broad-source cohort

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: complete auxiliary pair-clock estimate; independent audit requested.

This gives the exact summability gain for BCM's small recent-source
component. The mixed ordinary/cohort pressure is O(eta^gamma), and the
two-cohort contribution is O(eta^(1+gamma)), AFTER their actual mixture
coefficients are included. The ordinary-ordinary term remains unchanged
to leading order. The result concerns coherent pair numerators, not an
arbitrary age-tag subcurrent in an old chart.

## MCP1. One original law and its genuine source cohorts

Use BCM/MCT's scalar actual full-row law, bounded initial velocity,
fixed finite source rate nu>0 and bounded source marks |w|<=B.
The source may have a predictable mark law; its TOTAL compensator
is exactly nu dt. The full physical row stays increment-even and
stable-comparable, regardless of whether that marked channel alone
is even.

Fix a buffered interval J=[t_*,T] with t_*>0. Put psi(v)=arctan(v)
and
\[
 C(v,w)=(v-w)(\psi(v)-\psi(w))\ge0.
\]
Let g_e be the nonnegative compact spatial overlap kernel from
one common observation, of total mass one and support |x|<=Ce.

The normalized seeded age law is q_eta, and the BCM population is
\[
              \mu_\eta=(1-\eta)\mu+\eta q_\eta.
\]
Every pair below is formed from INDEPENDENT copies of the relevant
original marked experiment. Its event histories, true source
POSTstates and original postfutures are retained.

For positive phase populations lambda_t and kappa_t, define the
bilinear overlap pressure
\[
 {\cal P}_e(\lambda,\kappa)
 =\int_J\!\iint g_e(x-x')C(v,v')
             \lambda_t(dx,dv)\kappa_t(dx',dv')\,dt .
 \tag{MCP1}
\]
The field covariance rho P_psi-j m_psi integrates to one half
of this quantity when the two populations are identical.

Let beta be the original positive-age spatial PTC exponent, reduced
to be less than min(1,sigma), and set
\[
                  \gamma=\frac{\beta\sigma}{\beta+\sigma}>0.
 \tag{MCP2}
\]
The constants below may depend on the fixed buffer, horizon,
source bounds and structural row bounds, but not on eta or e.

## MCP2. Uniform short-lag clock after the later genuine source

The original bounded arctan product calculation gives, at every
actual pair stopping time S, the conditional potential bound
\[
 E\!\left[\int_S^T g_e(X_t-X'_t)C(V_t,V'_t)\,dt
                              \,\middle|\,{\cal F}_S\right]\le C_T .
 \tag{MCP3}
\]
This is the direct full-row version of PAP3: test the bounded
product F_e(X-X')[psi(V)-psi(V')], where F_e'=g_e and
0<=F_e<=1. The original even-row drifts of psi are bounded.
No future source has been forced or removed.

Consider either of the following pair laws from a time r onwards:

1. One original ordinary path and one genuine source cohort born at r.
2. Two genuine source cohorts, with the later birth at r and the
   other birth at some s<=r.

These are disintegrations of the true marked event measures, not
new Markov processes. Their conditional future inequalities are
the inequalities of the original law at its actual source stops.

If r>=t_*/2, the path whose source occurs at r has the ORDINARY
PREhistory law, by compensation of its deterministic rate.
Its position does not jump at the source. PTC therefore gives
\[
 \sup_x P_{\rm source\ at\ r}(|X_r-x|\le a)\le C a^\beta .
 \tag{MCP4}
\]
Independence of the two experiments makes this enough for the pair
left-separation estimate, even if the older cohort has no separately
proved spatial density or concentration estimate.

Both velocities have a uniform weak-critical maximal tail
C R^(-sigma) on the remaining fixed horizon. For a source cohort,
split its velocity into the ordinary PREvelocity, its bounded
true mark, and the original postsource increment; all three terms
have the required bound. An older source cohort has the same bound
at and after r.

Apply PAP's first-velocity-exit localization at r. Before either
|V| exceeds R, a pressure encounter by time r+u implies the
LEFT-measurable event |X_r-X'_r|<=2Ru+Ce. After the first exit,
use MCP3 at the actual exit stop. Therefore, uniformly in the
older birth time and in these two pair constructions,
\[
 E\int_r^{(r+u)\wedge T}g_e(X-X')C(V,V')\,dt
 \le C[(Ru+e)^\beta+R^{-\sigma}]
 \le C(u^\gamma+e^\beta),\qquad 0<u\le1.
 \tag{MCP5}
\]
The last choice is R comparable to u^(-beta/(beta+sigma)),
enlarged to exceed the fixed mark and initial scales. Larger u
is covered by MCP3.

The uniformity in the older birth is important. The later source
always supplies one ordinary PREposition at a positive original
age; no posterior source-age density is substituted into PTC.

## MCP3. Exponential age integration costs no logarithmic cutoff

Write B(u) for the expected increasing pressure clock starting
at one of the later birth times r in MCP2, and extend it constantly
after the physical endpoint. Then
\[
 \int_0^\infty e^{-u/\eta}\,dB(u)
        =\eta^{-1}\int_0^\infty e^{-u/\eta}B(u)\,du .
\]
Using MCP5 for u<=1 and MCP3 beyond it gives
\[
 E\int_r^T e^{-(t-r)/\eta}
                    g_e(X-X')C(V,V')\,dt
                 \le C(\eta^\gamma+e^\beta).
 \tag{MCP6}
\]
The same estimate holds with the exponential rate 2/eta.
This exact cumulative-clock integration avoids a logarithmic
age cutoff and its associated log loss.

If the later birth r<t_*/2, no positive-age left concentration is
needed: on the observed interval J its exponential age factor is
at most exp[-t_*/(2eta)]. MCP3 pays the entire remaining clock.
Such early births therefore give only exponentially small terms.

## MCP4. One cohort factor: the finite birth clock pays the slab count

The true age representation, with no history replacement, is
\[
 \eta q_\eta(t)
 =\eta e^{-t/\eta}\mu_t+
  \frac1\nu E\sum_{s\le t\ {\rm source}}
                  e^{-(t-s)/\eta}\delta_{Z_t}.
\]
Insert this into the SECOND factor of MCP1. By positivity and
Tonelli, source compensation/disintegration gives an integral
over the true birth time s, whose coefficient nu cancels 1/nu.
The future pressure is exactly the ordinary/source-cohort pressure
from MCP2.

For births s>=t_*/2, MCP6 pays each source-time integrand by
C(eta^gamma+e^beta). Integrating over the fixed finite source-time
range costs only its length. Earlier births and the seeded term
are exponentially small by MCP3. Hence
\[
 \boxed{\quad
 \eta\,{\cal P}_e(\mu,q_\eta)
                  \le C(\eta^\gamma+e^\beta).
 \quad}                                                   \tag{MCP7}
\]
This is the rigorous macroscopic summability gain. The eta factor
has canceled the age normalization; it has not multiplied and
summed an unweighted ordinary pressure over 1/eta slabs.

## MCP5. Two cohort factors: ordering the true births gives another eta

In the two-source term the independent event measures give
nu^2 ds ds', canceled by their normalized coefficients 1/nu^2.
Order the two true birth times, putting r=max(s,s') and
d=|s-s'|. For t>=r the exact age product is
\[
 e^{-(t-s)/\eta}e^{-(t-s')/\eta}
                  =e^{-d/\eta}e^{-2(t-r)/\eta}.       \tag{MCP8}
\]
At the later birth r, MCP2 applies uniformly in the earlier
source time. MCP6 with rate 2/eta pays the remaining future
clock by C(eta^gamma+e^beta). The birth-time integral satisfies
\[
                 \int_0^T\!\int_0^T
                     e^{-|s-s'|/\eta}\,ds\,ds'\le2T\eta .
\]
The two seed/source terms and the seed/seed term are exponentially
small on the buffered interval. Consequently
\[
 \boxed{\quad
 \eta^2{\cal P}_e(q_\eta,q_\eta)
                 \le C\eta(\eta^\gamma+e^\beta).
 \quad}                                                   \tag{MCP9}
\]
The two experiments are independent, so no same-path factorial
or diagonal event has been silently included. On the double
time integral the set s=s' has zero measure.

Letting spatial observation vanish at fixed eta in MCP7--9 gives
the stated O(eta^gamma) and O(eta^(1+gamma)) rates.

## MCP6. Coherent whole matrix numerators and a conditional binary extension

Use the ORIGINAL physical threshold r in [-L,L] and MC's matrix
\[
 N(\lambda)=
 \begin{pmatrix}P_\psi(\lambda)&-m_\psi(\lambda)\\
                -j(\lambda)&\rho(\lambda)\end{pmatrix},
 \qquad
 h_{<r}(\lambda)=(\rho_{<r}(\lambda),j_{<r}(\lambda)).
\]
Both depend linearly on the observed marked phase population.
The symmetric two-sample algebra in MC12--13 bounds the threshold
integral of the WHOLE pair numerator by C_L C(v,w). It therefore
applies also to each symmetric mixed-population pair.

Expanding both factors together and applying MCP7--9 proves
\[
 \limsup_{e\to0}\int_{J\times\mathbb R\times[-L,L]}
 \left|N_{\eta,e}h_{\eta,<r,e}
                  -(1-\eta)^2N_{0,e}h_{0,<r,e}\right|
                         \le C_L\eta^\gamma .
 \tag{MCP10}
\]
The ordinary whole pressure is globally bounded by MCP3. Since
gamma<1, the difference between (1-eta)^2 and one is smaller,
so also
\[
 \limsup_{e\to0}\int
          |N_{\eta,e}h_{\eta,<r,e}-N_{0,e}h_{0,<r,e}|
                         \le C_L\eta^\gamma .       \tag{MCP11}
\]
These are common-OBSERVATION physical numerator estimates.
They do not identify separately parametrized chart vector
densities merely by writing them at the same chart coordinate.

There is an exact conditional binary extension. Suppose the
two original label-conditioned experiments have the actual
FSG/GCR fidelity clearance and the PAP4 conditional opposite-label
linear-clock potential, with fixed constant C_K. Restrict each
current to its OWN genuine original fidelity survival and retain
the same immutable I in both factors of every mixture product.
Then the binary pair kernel is bounded by
\[
 C_L\{C(v,w)+1_{\{I\ne I'\}}|v-w|\}.
\]
Repeat MCP2--5 using that conditional linear clock on the
opposite-label part. The source PRElaw may be restricted by
genuine survival; this only decreases its small-ball and tail
upper bounds. True source-caused immediate deaths contribute
no future alive clock. Thus MCP10--11 hold with
h_(I,<r) and constant C_(K,L).

This does NOT prove a bound for the unsymmetrized old-chart
subcurrent N(mu_eta)h_(age,I). That term has an arbitrary
age-tag difference on same-original-color pairs. The coherent
sum of BOTH mixed numerator terms cancels that artificial tag
difference; dropping either term would lose the argument.
Actual death source and cutoff faces are separate from this
pressure estimate.

## MCP7. Observation order, receiving multiplication, and exact limitation

For each fixed eta first observe only the position. The mixture
has bounded total mass, and BCM/CST provide its local first
velocity flux. At fixed spatial width, the required moment
products converge in L1 as the common time observation is
removed. The time-after-space diagonal of BCI/MC therefore
preserves MCP10--11. No cross-time crossing estimate is used.

A bounded original receiving value U(t,x,r) on a retained compact
can multiply these ABSOLUTE numerator differences at its actual
physical threshold. This costs only its bound, not a derivative
or a family-uniform modulus. It still pays only the pressure
CHANGE from ordinary to mixture.

Indeed the exact nonnegative pressure expansion is
\[
 {\cal P}_e(\mu_\eta,\mu_\eta)
 =(1-\eta)^2{\cal P}_e(\mu,\mu)
   +2\eta(1-\eta){\cal P}_e(\mu,q_\eta)
   +\eta^2{\cal P}_e(q_\eta,q_\eta).
\]
The last two terms vanish by the new estimates; the first
survives with coefficient tending to one. MCT's whole-current
chart limit retains this ordinary current and identifies the
matching true birth/death cancellation. Neither note supplies
a favorable original-current sign or an activation trace.

Sources read completely:
PAP, root_positive_age_full_tail_pressure_decay.md,
a647e4ba5665a03d624542c73d6998209e75d812;
BCM, alternative_finite_clock_broad_cohort_mixture.md,
207d3b3f9874271190e66aa64703f9c5b06465f9;
MC, ../2026-11-02-evening/root_measure_clock_bounded_moment_chart.md,
ca74c551d2bc91ec3c3e46a48b05ecfc784914e8;
PTC, ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca.

The new steps are later-source localization, exact exponential
clock integration, and the extra eta from ordering two source
times. The unrestricted target remains unresolved.
