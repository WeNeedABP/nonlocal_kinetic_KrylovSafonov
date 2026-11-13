# Independent audit of the subexponential combined polynomial current

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Source: **SPC v1**, immutable blob
**1e1b06e24fc87de902e1325ee228a517ba72051d**,
notes/subexponential_ground_state_uniform_polynomial_current.md.
Verdict: **NO_GAP_FOUND in the pointwise combined-current and stated
weighted-law scope.** Global regression transport and cutoff passage
remain outside this result.

## 1. Ground-state ratios and canonical compensation

For g(v)=exp(-<v>^beta), 0<beta<1, the map <v> is 1-Lipschitz
and t^beta is beta-Holder on nonnegative arguments. Hence

|<v+w>^beta-<v>^beta|<=|w|^beta.

Direct differentiation gives bounded first and second logarithmic
derivatives of g. On |w|<=1 the ratio is uniformly bounded above
and below, and its first increment is O(|w|). The displayed
canonical small drift is therefore absolutely bounded, since
int_small |w|^2 nu is finite. Pairing the original even row gives
the uniformly bounded small potential. The large potential is
exactly the natural large rate minus the ORIGINAL large rate,
so its negative part is bounded while its positive part may grow.

These checks retain the actual compensated drift. No evenness is
attributed to Q after the ground-state change.

## 2. Gevrey reproducer: independent reconstruction and source check

I reconstructed the construction in SPC2 directly. For
zeta(t)=exp(-t^{-r}) on t>0, choose a complex disk of radius c_r t
whose arguments stay in a sector with Re(z^{-r})>=c'_r t^{-r}.
Cauchy's estimate gives

|zeta^(k)(t)|<=k! (c_r t)^(-k) exp(-c'_r t^{-r}).

Optimizing the right side in t yields
C^(k+1)(k!)^(1+1/r), using k!>=(k/e)^k. The flat extension is smooth.
The stated products and positive-denominator reciprocal preserve the
same Gevrey order by Leibniz' rule and the reciprocal derivative
induction. Thus an even compact frequency cutoff equal to one near
zero exists with Gevrey order 1/gamma, beta<gamma<1.

For its inverse Fourier transform, k integrations in a coordinate
of maximal |y_i| give C_a C^k(k!)^(1/gamma)|y_i|^(-k), including
each fixed derivative order a. Taking k comparable to |y_i|^gamma
gives the required stretched exponential decay. All nonzero
polynomial moments vanish because every derivative of the frequency
cutoff at zero vanishes. Polynomial reproduction is therefore exact
at EVERY finite degree.

I also checked the primary published source:
J.-C. Mourrat and H. Weber, "Global well-posedness of the dynamic
Phi^4 model in the plane", Annals of Probability 45 (2017),
2398-2476, DOI 10.1214/16-AOP1116, Section 2.1 and Appendix
Proposition 24. It independently records compact Gevrey cutoffs
equal to one on compact sets and their stretched-exponential Fourier
decay. Retrieved 2026-11-13:
https://sites.math.northwestern.edu/~auffing/papers/MourratWeber.pdf .
The SPC construction above is self-contained; no regularity theorem
from that paper is being imported into the kinetic problem.

The second-order remainder in the frozen H_v kernel preserves the
same stretched-exponential spatial bound, uniformly in the source
row. Its integral is zero. Since gamma>beta,

int |H_v(y)|^2 exp(|y|^beta)|y|^(n+sigma)dy

is uniformly finite, near zero and at infinity. This proves SPC7
without any degree-dependent seminorm.

The sign of the drift in H_v is correct: integrating a polynomial
against -b dot grad psi reproduces +b dot grad P. The shifted-kernel
and compensation terms reproduce respectively P(v+w), -P(v), and
-w dot grad P(v). Thus SPC8 is the exact small generator.

## 3. Large-rate cancellation and the one-sided inequality

Write r=i-P. The small part of -g^{-1}L_q[g r^2] is

2r L_Q^(sm)P-Gamma_sm P-V_sm r^2.

The large part, before ANY estimate or integration, is

-int_large Q(v,w) r(v+w)^2 nu(dw)
 +r(v)^2 int_large q(v,w)nu(dw).

In particular the unbounded natural large rate multiplying r(v)^2
has canceled. Replacing the remaining original q rate by the natural
Q rate would lose the central assertion.

The reproducing identity splits its large-y term as

-int_large r(v+y)H_v(y)dy + r(v)int_large H_v(y)dy.

Small-y Cauchy--Schwarz is paid by Gamma_sm; large-y Cauchy--Schwarz
is paid by the ACTUAL large receiving loss. The common weighted
kernel norm proved above is finite for both. Young's inequality
uses half of each negative term, and the bounded small potential,
original large rate, and H_v integral contribute only C r(v)^2.
This proves SPC9 with one constant independent of degree and label.

Every fixed polynomial has finite receiving loss at a fixed sender
because the receiving ground state has every polynomial moment.
There is no hidden finite receiving cutoff.

## 4. The two measure interfaces are distinct and valid

For the endpoint-weighted original population
mu_tilde=g(v)mu_t/a0, multiplication of the original weak equation
by g gives the exact generator-plus-potential equation and the
correspondingly weighted literal source. On compact smooth tests
all terms are legal; g and its first two derivatives are bounded.
The endpoint velocity moment bound follows simply by taking
sup_v |v|^p g(v).

The conservative density is a different object. Localizing its
product rule on velocity balls cancels the potential and gives a
local martingale. The lower bound V>=-C makes it bounded on a
finite prefix at every fixed starting point, hence a true
martingale. Càdlàg original paths have bounded ranges on compact
time intervals, so localization exhausts them and the potential
integral is finite pathwise. Its multiplicative construction
gives the claimed common conservative transformed family.

For the product-start version, the initial factor cancels exactly,
leaving g(V_t)e^{-int V}/a0. Optional stopping at the first velocity
exit supplies the displayed stretched-exponential path-sup tail;
the strict/decreasing-radius convention handles a càdlàg supremum.
Every fixed cutoff count moment transfers through the bounded
whole-prefix density and the original bounded cutoff intensity.

These conservative-law facts do not remove the reaction from SPC9.

## 5. Native domination and the precise global gap

Let a_S=int r0 g_S for the earlier Student ground state. On the
same original path, the ratio of the nonconservative endpoint
weight to its conservative Student product-start weight is

(a_S/a0) [g(V_t)/g_S(V_t)] exp(int_0^t V_S).

The Student potential is bounded above and the ratio g/g_S is
bounded. This proves SPC19 uniformly on the fixed prefix, including
the same immutable color and source coordinates. It transfers
nonnegative SAME-profile ordinary endpoint fidelity, followed by
time integration. It does not identify the two generators,
posteriors, or harmonic future values. At literal births, multiplying
r0 by g and dividing by a0 leaves the spatial/color birth masses
unchanged.

The source correctly keeps global regression legality separate.
For example, integrating the large receiving loss against mu_tilde
cancels its incoming g(v). An endpoint moment bound for mu_tilde
therefore does not by itself bound that receiving integral with
unbounded output-dependent regression coefficients. Similarly,
separating the reaction, full natural mean, and full square can
create divergent terms even where their combined original
expression is meaningful.

Compact output/time localization is compatible with the pointwise
inequality. Removing those cutoffs requires a proof for the actual
regression experiment, its auxiliary observation moments, and the
combined receiving expression. No such new global passage or
degree-uniform transport estimate is supplied by this audit.
