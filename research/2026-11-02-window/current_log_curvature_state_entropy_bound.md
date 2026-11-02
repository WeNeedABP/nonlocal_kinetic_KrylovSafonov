# Stable-scale signed state bounds for relative and binary information

Date: 2026-11-02. Author: /root/signed_current. Status: proved extension
of the inherited ASR2 / reconstructed TCW3 state estimate to a class
of convex relative entropies; independent audit requested.

ASR2 already proves the psi case with an N-only signed bound. This note
does not claim that bound as new. The useful additional cases are
ordinary relative KL and binary mixing information, for which the
state cost is proportional to the smaller population without a
small-mass logarithm. It is not a Gaussian heat-loss contraction.

## LCS1. Exact state scope and entropy class

Use TCW's fixed product rational observation in the terminal frame.
For the mark displacement ell_a(w)=(-a w,w), set

                 D=R^(-1)+|a|/S.

Let m,n be the observed nonnegative populations, of masses M,N. Their
physical state contributions c_m,c_n come from their respective
predictable incoming weights and actual even rows, each bounded by
Lambda |w|^(-d-sigma), 0<sigma<2. The two posterior rows need not be
equal. Changes of the weights at births or jumps are separate source
or response terms; they are not included in c_m,c_n here.

Let Phi be C3 on (0,infinity), convex and continuous at zero, normalized
by Phi(0)=0. Suppose, for a fixed A<infinity,

 0<=r Phi'(r)-Phi(r)<=A r,
 |r Phi''(r)|+|r^2 Phi'''(r)|<=A,       r>0.         (LCS1)

Adding an affine function does not change state production, because
each state operator conserves its own mass. Thus the normalization
places no restriction on centered variants of these entropies.

The claim is the signed upper estimate

 C_Phi:=integral Phi'(r)c_n
                    +[Phi(r)-rPhi'(r)]c_m
                    <=C_(d,sigma,kernel) A Lambda D^sigma N,
 r=n/m.                                             (LCS2)

For general uncapped priors define the state terms by the pulled-back
generator increments. The recent term below is absolutely bounded;
the old term has bounded positive part and may equal minus infinity.
An undefined difference of divergent integral pairings is not intended.
If the usual finite-entropy chain rule is justified, LCS2 bounds its
actual state contribution.

## LCS2. The old observed state has a pointwise lower bound

The common rational kernel k has

 |D_(ell_a(e))^2 k|<=C D^2 k,
 k(z+ell_a(w))/k(z)<=exp[C log(1+D|w|)].            (LCS3)

On |w|D<=1 the symmetric kernel difference is bounded below by
-C D^2|w|^2 k(z). On |w|D>1 its lower bound is simply -2k(z),
because both receiving kernel values are nonnegative. Pair the actual
row before averaging over its incoming history. The radial integrations
then give the pointwise inequality

                    c_m>=-C Lambda D^sigma m.      (LCS4)

No pointwise upper bound of this kind is asserted. A receiving shift
may have a large density relative to the unshifted old observation.

The old entropy test Phi-rPhi' is nonpositive and its magnitude is
at most A r. Hence LCS4 immediately pays its UPPER contribution:

 integral [Phi(r)-rPhi'(r)]c_m
                        <=C A Lambda D^sigma N.    (LCS5)

This is the same one-sided mechanism used in ASR2. It retains the
favorable sign of large old receiving terms rather than bounding
their absolute values by a polynomial moderation factor.

## LCS3. The recent backward test has the natural stable bound

The ratio derivatives of two positive rational convolutions satisfy

 |D_(ell_a(e))r|<=C D r,
 |D_(ell_a(e))^2r|<=C D^2 r.

The chain rule and LCS1 therefore give

             |D_(ell_a(e))^2 Phi'(r)|<=C A D^2.    (LCS6)

For any two positive arguments, integrating r Phi'' along the
logarithmic variable gives

       |Phi'(r_1)-Phi'(r_0)|<=A|log(r_1/r_0)|.

The two-sided common-kernel moderation in LCS3 bounds the latter
logarithm, after a physical mark, by C log(1+D|w|). Thus

 |Phi'(r(z+ell_a(w)))-Phi'(r(z))|
                              <=C A log(1+D|w|).   (LCS7)

Pair small marks and use LCS6. Use LCS7 on the large band. For each
actual incoming history, including its own measurable row,

 |L_history O^*[Phi'(r)]|
  <=C A Lambda {D^2 integral_(|w|<=D^-1)|w|^2 nu(dw)
            +integral_(|w|>D^-1)log(1+D|w|)nu(dw)}
  <=C A Lambda D^sigma.                            (LCS8)

The convolution pullback O^* preserves these derivative and shift
bounds. Integrating against the incoming recent weight costs N,
proving LCS2 together with LCS5. Both radial integrals are finite
for the FULL stable tail; no finite first tail moment is needed.

When Phi' is unbounded near zero, its increments, rather than the
individual generator terms, are the basic quantities. Positive rational
convolutions of two nonzero finite measures have log ratios growing
at most logarithmically at infinity: use positive mass in one compact
set for each lower bound, and the kernel maximum for each upper bound.
Thus the observation pullback of Phi' is finite at each point. LCS8
then defines its bounded generator even when an uncentered global
entropy integral would be infinite.

## LCS4. Three concrete entropies and the small-population gain

The following functions fulfill LCS1 with a universal A:

1. psi(r)=(1+r)log(1+r)-r. This recovers ASR2/TCW3.

2. Phi_KL(r)=r log r-r, with Phi_KL(0)=0. Here
   rPhi'-Phi=r, rPhi''=1 and r^2Phi'''=-1. Adding the old mass gives
   the generalized relative KL. Its state upper bound is C Lambda
   D^sigma N, with no dependence on a ratio cap or log(1/N).

3. Phi_bin(r)=r log r-(1+r)log(1+r). Here

       rPhi'_bin-Phi_bin=log(1+r)<=r,
       rPhi''_bin=1/(1+r),
       r^2Phi'''_bin=-(1+2r)/(1+r)^2.

   Its perspective is the symmetric binary mixing functional

       C(m,n)=integral [m log(m/(m+n))+n log(n/(m+n))].

   Therefore LCS2 can be applied in either population order. One gets

       C_bin,state <=C Lambda D^sigma min(M,N).     (LCS9)

The binary functional itself lies between minus the binary mass
entropy and zero. Adding its mass normalization gives a nonnegative
information functional. State operators conserve both masses, so
that normalization changes neither side of LCS9. Source/death
derivatives of the mass normalization must still be kept separately.

For a finite-entropy evolution, logarithms at zero can be regularized
before using a chain rule. For example

 (r+epsilon)log(r+epsilon)-epsilon log epsilon-r

has the same uniform curvature/old-test bounds as Phi_KL and tends
to it. The analogous difference of the two shifted log terms works
for Phi_bin. Passing such evolution identities requires their actual
source and entropy integrability; LCS2 alone does not assert every
possible nonlinear time chain rule.

The centered affine-contraction remainder in MCG/ASP is another
example. Subtract its value at zero, which does not change state
production. For rho bounded away from zero its constant in LCS1 is
C_(kappa,rho_min)(1-rho). Thus its signed state upper cost has the
same small factor as its small-lag entropy deficit.

## LCS5. Application and the distinction from the remaining heat debt

If a checked actual age decomposition has a positive correction of
mass B<=C/log(1/h), then its binary state production at this fixed
observation is bounded above by

                 C Lambda D^sigma/log(1/h).         (LCS10)

This requires the corresponding incoming cohort weights to be
predictable and nonnegative. Any future-response jump or extra
source/death term must be included separately. No cap-dependent
kernel comparison from an older note is inherited automatically.

LCS9--10 have no small-mass logarithm because they bound SIGNED
physical state production with the correct old receiving sign. They
do not bound the absolute value, the indefinite physical transport
current, or the binary Gaussian heat loss of RHM. In particular they
do not contradict the static SMH sharpness calculation and do not
undo OBL's failure of generic native-to-observed heat-loss contraction.

The remaining opportunity is to use LCS9 in a complete actual
chronology with its source terms and both entropy faces. An entropy
value bound B log(1/B) at an unpaired endpoint is not removed merely
by this sharper state estimate.

## Sources and comparison

- `../2026-11-01-window/stable_diagnostic_actual_student_resolution_bound.md`,
  ASR2, blob `02cce641b0bcf7146b4ce523d19f6e7eb9063287`.
- `direct_terminal_commuting_entropy_window.md`, TCW1--5, revised blob
  `345d83d82e32f4a2fdb1a566bf6026964c53b97b`.
- `current_recent_mixing_heat_bound.md` and
  `current_observation_creates_binary_heat_loss.md` for the distinct
  heat-loss quantity and its observation-order restriction.
