# Independent audit of product-born kinetic encoding and short harmonic calibration

Date: 2026-11-13 UTC. Reviewer: /root/native_communication.
Exact source reviewed: **KEC version 1**,
a4a9088aef0551f4871e62fe684f00760c4102cb,
notes/product_born_kinetic_encoding_and_short_harmonic_calibration.md.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

This audit certifies the actual full-row posterior risk gap, the genuine
same-Student-row short terminal harmonic field and its vanishing energy,
and the stated failure of a structural local current estimate uniform
over this experiment family. It does not certify a target counterexample
or failure of NLA's fixed-reward native route.

## 1. Actual original process and product start

The coefficient q_e(v)=q_0[1+delta cos(v/e)] has the same positive upper
and lower bounds for every e. It is independent of the increment, hence
increment-even, and is smooth at each fixed e. No bound on its state
derivatives uniform in e is assumed or needed.

A bounded strictly positive speed time change of the full symmetric
stable velocity process gives the generator q_e(v)L_sigma and a
conservative process. The kinetic coordinate is its actual time
integral. This does not remove small or large physical marks.
The two colors have the same velocity/path law because q_e depends
only on v and the initial product velocity is independent of I.
Their spatial trajectories differ exactly by pi*T*e.

The source is one literal product START at time zero. It is not
identified with the particular native first-source population from a
complete HBA birth strip. The two prescribed initial spatial locations
also approach one another as e tends to zero. The source makes no
assertion that a native normalized profile supplies those labels.

## 2. The stochastic ballistic error includes all marks

For J_t=int_0^t r dV_r, integration by parts gives
X_t-tV_t=X_0-J_t exactly.

I reconstructed the tail estimate by splitting according to |r w|>a.
The large-J-jump probability is bounded by
C a^(-sigma) int_0^t r^sigma dr. The complementary compensated
martingale has second moment at most
C a^(2-sigma) int_0^t r^sigma dr. Whenever the split moves marks
across the original unit cutoff, the finite annular compensation
vanishes by increment evenness. It does not require an absolutely
integrable first moment of all large marks.

Thus
\[
 P(|J_t|>a)\le \min(1,Ct^{\sigma+1}a^{-\sigma}),
\]
and integrating the tail gives KEC7 for every 0<p<sigma.
For the chosen p<min(1,sigma) and t_e=k e^sigma,
\[
 E\min(1,|J_{t_e}|/e)
   \le E|J_{t_e}/e|^p\le C e^{\sigma p}.
\]
The bound is valid for the actual state-dependent jump intensity;
no independent-increment assertion for V is hidden.

## 3. Full Fourier/Dynkin signal

For a smooth bounded envelope a(v)=g(v)h(Tv), the full product identity is
\[
 L_\sigma(a\cos(v/e))
  =aL_\sigma\cos(v/e)+\cos(v/e)L_\sigma a
        +\int\Delta a\,\Delta\cos(v/e)\,\nu.
\]
The small cross integral is bounded by
\[
 C\int_0^1 r^{-\sigma}\min(r/e,2)\,dr,
\]
which is O(1), O(1+|log e|), or O(1+e^(1-sigma)) in the three
respective regimes. The large part is uniformly bounded.
These bounds are all o(e^(-sigma)). This verifies KEC9, with
the complete stable generator and the stated positive c_sigma.

B_e is a linear combination of the three envelope modes of frequencies
0,1/e,2/e. Hence its generator has supremum at most C e^(-sigma).
Riemann--Lebesgue applies to the integrable function eta*a and gives
\[
 E B_e(V_0)=q_0\delta m_a/2+o(1),\qquad
 E[a(V_0)\cos(V_0/e)]=o(1).
\]
Choose k once and sufficiently small. Dynkin for B_e keeps its
expectation above q_0 delta m_a/4 on [0,k e^sigma]. Dynkin for
a cos(v/e) then produces the fixed negative expectation in KEC11.
The row is the same q_e during both calculations.

Because a has a uniformly bounded full generator, its expectation
changes by O(t_e). Replacing h(TV) by h(F) costs o(1): h is bounded
and Lipschitz, and the truncated J estimate handles orders sigma<=1
without claiming E|J| is finite. The fixed spatial shift and Gaussian
also tend to zero. Thus M_0=m_a+O(e), M_(t_e)=m_a+o(1), with m_a>0.
The weighted mass is not incorrectly treated as conserved.

## 4. Gaussian width and initial posterior comparison

The Gaussian standard deviation is e^2 and is FIXED throughout each
experiment. Its variance is e^4. It is not varied with physical time.

In the color-one initial density, set the old velocity equal to the
new velocity minus pi*e. This aligns the Gaussian arguments exactly:
\[
 f-\pi Te-T(v-\pi e)=f-Tv.
\]
The remaining factors eta*g and rho shift by pi*e and have bounded
logarithmic first derivatives. Their ratios are between exp(-Ce)
and exp(Ce), globally in (f,d). This proves the uniform initial
posterior estimate, independently of the small Gaussian width.
The common factor h(f) cancels from the density ratio.

Thus the weighted color posterior is 1/2+O(e), even though weighting
may slightly change the marginal color masses. The exact identity
\[
 R=M/4-\tfrac14E[G\,E(C_I\mid F,D)^2]
\]
does not require the weighted prior to be fair. It proves KEC13.

## 5. The fixed observed statistic really gives a risk gap

At t_e, the two phases of cos(F/(Te)) differ by pi, while C_I changes
sign. Averaging the two colors gives the mean of the two h factors
displayed in KEC14. Replacing those factors by h(TV) costs o(1).
The phase error is bounded by a constant times
\[
 \min(1,|J_{t_e}|/e)+e|Z|,
\]
whose expectation tends to zero. Therefore the covariance of the
ACTUAL observed statistic with C_I has fixed nonzero magnitude.

Conditional Cauchy--Schwarz in the finite weighted measure gives
\[
 E[G z_t^2]\ge |E[G C_I S_e]|^2/E[G S_e^2]
                \ge c_*^2/(4M_t)
\]
for small e. Combining this with the two mass limits and the initial
posterior estimate yields a positive fixed risk drop. This is a
variational statement about the unrestricted posterior of the same
joint observation. It is not merely a test-statistic expectation
or a separately refitted phase distribution.

The auxiliary Y is not revealed. It is irrelevant to this particular
bounded statistic but remains in the posterior observation throughout.

## 6. Genuine Student-natural harmonic field and full energy

For s(v)=<v>^(-1-sigma), even pairing bounds the small part of
L_sigma s/s. On |w|>1 the stable tail is bounded by a constant times
s(w); the standard elementary split of s*s gives s*s<=Cs.
This bounds the complete large receiving rate and the full potential
q_e L_sigma s/s uniformly in e.

The product-start likelihood is exactly
\[
 s(V_t)a_S^{-1}\exp[-\int_0^t\mathcal V_e(V_r)dr].
\]
Both its upper bound and the lower comparison by a constant times
s(V_t) hold on the fixed time range, because the potential is bounded
on both sides. The localized ground-state martingale is bounded for
each starting point and is a true martingale. The transformed initial
velocity density is eta*s/a_S. Its canonical non-even small drift and
every large mark remain.

At the terminal time,
\[
 X_{t_e}-t_eV_{t_e}=X_0-J_{t_e},
\]
so the reward error from I is bounded by
C min(1,|J_{t_e}/e|^p). The original moment bound and the bounded true
likelihood give the absolute and squared native errors in KEC19.

For fixed e the reward and coefficients have the bounded individual
spatial/velocity derivative norms required by the classical natural
backward construction; local time regularity is sufficient. The field
U_e is genuinely harmonic on [0,t_e] for the SAME Q_e^S.

Its bounded martingale square identity gives the full predictable
jump energy, including all receiving tails:
\[
 E^S\int_0^{t_e}\Gamma_{Q_e^S}U_e
       =E^S|Y_e-U_e(0,Z_0)|^2
       \le E^S|Y_e-I|^2.
\]
The last step uses I measurable at the actual initial state and the
conditional-mean minimum. Conditional Jensen also gives the uniform
time absolute fidelity.

Since g/s is bounded and h<=1, the exact likelihood comparison pays
both energy and fidelity under the original JBP weighted expectation.
It does not refit U or change its row. The unrestricted U-risk differs
from bit-risk by at most twice that absolute error, so the fixed risk
drop transfers to U-risk.

## 7. Precise local-current implication and its finite-class limit

Under the reverse parameter tau=T-t, integrating a structural upper
current bound over [T-t_e,T] yields
\[
 R_e(0)-R_e(t_e)
       \le C t_e+C\int_0^{t_e}E[G_t\Gamma U_e]dt+o(1).
\]
The right side tends to zero, contradicting the established gap.
The sign of this integration is correct. There is no interior
immigration or varying Gaussian-width term on that postbirth interval.

For each fixed e, observation densities are smooth and positive.
The paired original generator applied to their kernel is integrable
in output: small marks use its fixed-e second-derivative bounds and
large marks use finite original rate. Thus one may differentiate
the complete observed densities in L1 and use the homogeneous Brier
envelope, or localize and pass through the same bounded tests.
The mass and potential terms are included in the complete current.

The finite-class statement in KEC6 is valid ONLY with constants
uniform over those classes: first approximate the two endpoint
unrestricted risks at fixed e by nested dense bounded classes,
then apply such a uniform estimate.

It does NOT rule out a bound with a coefficient C_dictionary multiplying
the energy, or a bound whose constants depend on the fixed positive
observation floor, in BTR-U's different order of limits. The statistic
needed here has frequency 1/(Te), and the Gaussian width tends to zero
with e. A fixed finite dictionary need not exhibit this risk drop
as e tends to zero. This distinction is material and is retained.

## 8. Velocity-score consequence

Distributional integration by parts with compact cutoffs gives
\[
 |E\cos(V_t/e)|\le e\|D_v\mu_{e,t}\|_{\rm TV},\qquad
 |E\cos(2V_t/e)|\le(e/2)\|D_v\mu_{e,t}\|_{\rm TV}.
\]
The cutoff derivative error vanishes using only finite mass.
Substitution into q_e cos(v/e) gives the lower bound in KEC7.

Dynkin for cos(v/e) bounds the time integral of E[q_e cos] in absolute
value by C e^sigma. Rearranging yields
\[
 \int_{t_0}^{t_1}\|D_v\mu_{e,t}\|_{\rm TV}dt
       \ge c\delta(t_1-t_0)/e-C e^{\sigma-1}.
\]
If the left side is infinite the assertion is automatic.
For fixed positive time length the second term is lower order than
1/e. This proves the claimed score-propagation obstruction. As the
source states, it is distinct from the posterior claim; a common
density factor can cancel in a posterior.

## 9. Exact scope of this audit

KEC is a genuine kinetic product-born experiment with one full,
smooth, increment-even coefficient and a genuine same-natural-row
harmonic field. It excludes the stated STRUCTURAL local estimate
based only on those premises and harmonic jump energy.

It is not the native target family. In particular:
- the terminal reward and horizon shrink with e;
- the v1 terminal reward depends on x-t_e v, rather than being
  NLA's fixed future integrated spatial reward;
- the Gaussian width and information-resolving predictor also vary;
- no GSM selected-folded-profile relation or sharp native common
  decoder hypothesis is supplied;
- there is one initial product start, not the complete HBA source
  chronology with its fixed buffered future strip.

These restrictions leave the specific native BTR-H gate open.
No target refutation, fixed-dictionary impossibility, or generic
failure of a source-to-fine signed identity is certified.
