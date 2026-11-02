# Full-row observation risk bound and its critical scale loss

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: written auxiliary theorem, self-checked; independent review requested.
This controls a specified noisy Bayes risk on the ORIGINAL physical law.
It does not prove overlap of the unsmoothed time-position occupations.

Sources: CPI1 in `covariance_proposal_information_calibration.md`; the exact
binary current BCI at `../2026-10-28-window/finite_annulus_binary_current_interface.md`;
BRE1 at `../../binary_relative_entropy_power_probe_20261027a.md`.
All calculations below are reconstructed directly, with no external theorem
application beyond conditional expectation and scalar Gronwall.

## ORB1. Actual law and a transported independent observation

Let I be a binary label measurable in the retained INITIAL filtration and
unchanged thereafter. In particular I is predictable for the actual law;
it is not a terminal label revealed by an anticipative enlargement.
Let (X_t,V_t), 0<=t<=T, be ONE actual
pure-jump kinetic law with X'=V and velocity jump compensator
k_t(w)|w|^(-d-sigma)dw dt, 0<sigma<2, lambda<=k_t(w)<=Lambda and
k_t(w)=k_t(-w). The row may depend on retained physical history. The
symmetrically compensated small-jump convention is used. No common
Markov transition, phase density, or spatial regularity of k is assumed.
There are no killing or exit identifications in this whole-space lemma.

Pass to free coordinates W_t=(X_t-tV_t,V_t). Their physical jump is
ell_t(w)=(-tw,w), and there is no continuous transport drift. This avoids
any first-moment assumption on V when sigma<=1. Choose an independent
noise G=(Gx,Gv) with the product Student density

    g(x,v)=C (rx rv)^(-d)
       (1+|x/rx|^2)^(-m)(1+|v/rv|^2)^(-m),

where m>d/2 is fixed and rx,rv>0. Observe O_t=W_t+G; physical t is
retained exactly. Equivalently the original phase observation adds the
freely transported noise (Gx+tGv,Gv). Put

    p_t=law(O_t),  b_t(o)=E[I|O_t=o],
    R(t)=E[b_t(O_t)(1-b_t(O_t))].

R is the Bayes mean-square error for predicting I from this observation.
The coefficient posteriors are a_t(o,w)=E[k_t(w)|O_t=o] and
c_t(o,w)=Cov(I,k_t(w)|O_t=o). They are increment-even.

The observation kernel is a proof device with explicit relative derivatives;
no assertion is made that it solves the original equation or that these
colored laws share a common observed generator.

## ORB2. Relative scores bound the binary logit uniformly in the prior

Write A_t=rv^(-1)+t rx^(-1). Direct differentiation of the displayed
Student density gives, for the directional derivative D_ell in direction
ell_t(w),

    |D_ell g|<=C A_t |w| g,
    |D_ell^2 g|<=C A_t^2 |w|^2 g.                 (ORB2.1)

The constants depend only on d,m. Convolution with either positive tagged
measure preserves these bounds. If neither label has zero mass, write
p1=b p and p0=(1-b)p. Both are strictly positive and smooth. For the logit
L=log(p1/p0),

    |D_ell L|<=C A_t|w|,
    |D_ell^2 L|<=C A_t^2|w|^2.

Since b=exp(L)/(1+exp(L)), differentiation gives

    |D_ell b|<=C A_t|w| b(1-b),
    |D_ell^2 b|<=C A_t^2|w|^2 b(1-b).             (ORB2.2)

Along a segment with A_t|w|<=1, the ratio of b(1-b) at its points is
bounded by a structural constant, using the first logit bound. Thus

    |b(o+ell)+b(o-ell)-2b(o)|
       <=C A_t^2|w|^2 b(o)(1-b(o))               (ORB2.3)

for A_t|w|<=1. For larger marks its absolute value is at most two.
The zero-mass label cases have R=0 and all currents vanish.

Conditional on O=o, let k1=E[k|I=1,O=o], k0=E[k|I=0,O=o]. Then exactly
c=b(1-b)(k1-k0), hence

    |c_t(o,w)|<=(Lambda-lambda)b_t(o)(1-b_t(o)).   (ORB2.4)

No coefficient derivative is used.

## ORB3. The complete actual even current obeys a risk-weighted bound

The exact information derivative on free coordinates is the BCI/BRE
expression, now with ell=ell_t(w):

    -R'(t)=T(t)
      =int nu(dw) int p[2 c_w delta_ell b-a_w(delta_ell b)^2]do.

Pairing w and -w first is mandatory. It gives

    T(t)=int nu(dw) int p{
       c_w[b(o+ell)+b(o-ell)-2b(o)]
       -(a_w/2)[(delta_ell b)^2+(delta_-ell b)^2]}do. (ORB3.1)

The last term is nonpositive. Combining ORB2.3--4 for A_t|w|<=1,
and the trivial large-mark bound otherwise, yields

    T(t)<=C (Lambda-lambda) R(t)
               int min(1,A_t^2|w|^2)|w|^(-d-sigma)dw
          =C_(d,sigma,m)(Lambda-lambda) A_t^sigma R(t).
                                                              (ORB3.2)

This includes the entire infinite-activity original row and is independent
of the number of radial coefficient fields. The full symmetrized current
is absolutely integrable: its negative square terms are bounded by
C Lambda min(1,A_t^2|w|^2), while ORB2 controls the covariance part.

For completeness, the derivative identity can be justified directly,
without differentiating a rough posterior in time. In the fixed free
coordinates, convolution of the actual weak jump equation gives absolutely
continuous L1 curves p_t,q_t, where 0<=q_t<=p_t and their L1 derivative
bounds are C Lambda A_t^sigma. This follows by applying the centered
translation estimate to g and integrating against the finite actual law.
The quadratic perspective q^2/p has derivatives -b^2 and 2b, both bounded;
its chain rule follows first on compact sets with p bounded below and
then by L1 truncation. This produces ORB3.1 almost everywhere. Alternatively
use finite mark cutoffs, the same uniform centered bound, and dominated
convergence on the original law. The latter is testing a fixed original
law, not replacing its dynamics by a cutoff process.

Scalar Gronwall now gives the explicit lower bound

    R(t)>=R(0) exp[-C (Lambda-lambda)
                   int_0^t (rv^(-1)+s rx^(-1))^sigma ds].  (ORB3.3)

For rx=T rv and 0<=t<=T, it simplifies to

    R(t)>=R(0) exp[-C (Lambda-lambda)t rv^(-sigma)].         (ORB3.4)

When Lambda=lambda, the covariance vanishes and the exact statement is
R'(t)>=0. This agrees with ordinary information contraction under the
constant-row additive physical channel.

## ORB4. Exact single-proposal contrast coefficient

CPI1 can be sharpened pointwise. For a proposal cap R0>Lambda, set
l=lambda/R0 and u=Lambda/R0. The acceptance-information gain S conditioned
on a given old observation is at most

    theta(l,u) b(1-b),
    theta(l,u)=[sqrt(u(1-l))-sqrt(l(1-u))]^2<1.     (ORB4.1)

To verify the coefficient, first take the extremal conditional acceptance
probabilities l,u. When l=u the gain is zero and the assertion is immediate.
For l<u, with a=l+(u-l)b, the gained variance divided by the old
variance is

    (a-l)(u-a)/[a(1-a)].

Its derivative vanishes at

    a*=sqrt(lu)/[sqrt(lu)+sqrt((1-l)(1-u))],

and substitution gives theta(l,u); endpoints give zero. Probabilities
inside [l,u] cannot increase this maximum: their two-output channel is a
garbling of the channel with endpoints l,u. Explicitly if p1>=p0, put
B=(p1-p0)/(u-l), A=p0-Bl; then 0<=A<=1-B and the map with output
probability A+B Y conditional on endpoint bit Y realizes p0,p1. Conditional
variance contracts under this extra randomization. Reverse the labels
if p1<p0. Thus ORB4.1 holds for arbitrary bounded latent coefficients.

At cap R0=2Lambda one has u=1/2 and theta<=1/2. The proposal cannot
reveal more than half of the still-unobserved binary variance. CPI1 then
implies R_after>=(1-theta)R_before, since erasing the proposal bit only
increases risk. Infinite activity still prevents multiplying this crude
one-proposal estimate over all marks: ORB3's centered bound is what pays
small marks, at the displayed observation-scale cost.

## ORB5. What this does and does not close

ORB3 is a full-row, same-law, radial-complexity-independent estimate for a
specified noisy observation risk. It also bounds the increase of observed
information by the real time-face loss R(0)-R(t), which can be order one
when the original profile terminal error is zero (CPI3).

The rate is critical: at a velocity observation scale rv=h^(1/sigma),
it is C/h. For a fixed physical interval it diverges as the observation
is removed. Therefore this theorem does NOT provide a nonzero limiting
risk or overlap at h=0, and it does not pay the continuation combination
in FPR3--4 by a quantity tending to zero with sharp-profile error.
The calculation locates the exact scale loss that a genuinely kinetic
improvement must remove or compensate. At a physical duration comparable
to h, the risk retention is structural, but the retained observation still
has nonzero noise; replacing it by actual projected occupation is unpaid.

