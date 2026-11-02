# Observation variance and a response paid by actual information loss

Date: 2 November 2026. Author: `/root/physical_response`.
Status: complete auxiliary candidate; independent audit requested.
Dependencies: EPM, BEM, FPR, and SPR3 in this folder. The exact original
profile `U` is retained for the microscopic-cutoff hypotheses of FMC.
This note does not prove a positive structural communication gain.

## OVR1. Three moments under ONE observation

Use EPM's selected actual untagged Markov law and BEM's notation

    mu_t=Law(Z_t),  B_t=b_t(Z_t)=E[I|Z_t],
    q_t=b_t mu_t,  n_t=b_t^2 mu_t,
    r_t=q_t-n_t,   L=H(0)-H(T)=D(total),
    H(t)=E B_t^2.

The actual Borel feedback row is the same for `mu` and `q`; `n` has the
nonnegative loss measure `D`. At each time use ONE independent positive
convolution observation `O_h=Z_t+G_h`. Define

    p_h=S_h mu_t,  q_h=S_h q_t,  n_h=S_h n_t,
    beta_h=q_h/p_h,
    V_h=n_h-q_h^2/p_h >=0.                              (OVR1.1)

There is an exact nonnegative decomposition of observed binary risk:

    q_h-q_h^2/p_h = S_h r_t+V_h.                        (OVR1.2)

Pointwise, `V_h/p_h` is `Var(B_t | O_h)`. The first term is the original
state-label uncertainty averaged through the observation; the second is
uncertainty created by hiding phase in that observation. For the sharp
family the integral of the first term is `O(alpha)`, but the second need
not be small at a fixed positive noise width.

Since the selected coefficient is a function of the CURRENT untagged state,

    E[I|O_h]=E[B_t|O_h],
    E[I k(t,Z_t,w)|O_h]=E[B_t k(t,Z_t,w)|O_h].             (OVR1.3)

Thus the frozen BCI currents of `I` and `B_t` are EXACTLY equal, at every
fixed finite receiving annulus and every allowed observation. No error
estimate or approximation by `U` is needed for this equality.

## OVR2. Original-row variance balance and the real observation faces

For a direct full-row time calculation, use the free coordinates
`W_t=(X_t-tV_t,V_t)` and ONE fixed positive Student convolution `g` from
ORB. The physical receiving shift is `ell_t(w)=(-tw,w)`. Write `p,q,n,V`
for the convolved pushforwards of the three measures in OVR1. Its old
conditional coefficient moments are

    a=E[k|O],  c=E[k B|O]-a beta,
    j(o,w)=E[k(B-beta(o))^2|O=o].                         (OVR2.1)

In particular `j>=lambda V/p`. Convolution of BEM's equation gives

    partial_t n = (1/2)int delta_(ell_t(w))^2
                              S_g[k(t,.) b_t^2 mu_t]nu(dw) - D_g,
                                                            (OVR2.2)

where `D_g(dt,do)=int g(o-Theta_t z)D(dt,dz)do` is nonnegative and has
total mass `L`; `Theta_t(x,v)=(x-tv,v)`. The analogous equations for
`p` and `q` have no `D_g`. All small and large physical jumps remain.

The Student centered derivative bound makes the collision terms locally
integrable as L1 functions of `o`. Thus the equations for `p,q` are L1
absolutely continuous; `n` may also have the negative measure-valued
time changes contributed by `D_g`. The quadratic perspective chain rule
for `q^2/p` is justified exactly as in ORB3.

On a finite mark annulus, the pointwise collision part of `partial_t V`
has the exact expression

    int_A {p(o-ell) E[k(B-beta(o))^2 | O=o-ell]
                        -p(o) j(o,w)}nu(dw).            (OVR2.3)

The FULL source `D_g` is subtracted once in the full equation, after all
collision parts are assembled. It is not assigned to an annulus. This
convention prevents double counting of an information source whose
physical-band decomposition has not been proved.

Expanding the incoming square around the old mean `beta(o-ell)` separates
the flux of `p j` and the NEGATIVE of the incoming BCI current. This exhibits
both the nonnegative incoming-square mechanism and the original coefficient
covariance; no covariance term is deleted.

After integration in output, the full current `T_g(t)` satisfies the exact
global identity with both actual time faces:

    int_0^T T_g(t)dt = int V(0,o)do-int V(T,o)do-L.        (OVR2.4)

Indeed `int n=H(t)`, while `int q^2/p` has derivative equal to the full
BCI information current, and `H(0)-H(T)=L`. This argument remains valid
with the actual state-posterior endpoint values even if information loss
has a time atom. For a smaller time interval, repeat the identity using
that interval's actual endpoints; do not silently assign an endpoint atom
of `D` to a particular one-sided convention.

For an observation in the original phase with a different time dependence,
its exact kinetic/noise commutator must be added to this balance. The free
coordinates above pay that transport term by the explicit changing shift
`ell_t`; they do not remove a commutator from a different observation.

## OVR3. A bounded actual terminal predictor replaces the current color

Let

    Q_t=E[B_T|F_t].                                     (OVR3.1)

This is a genuine bounded FORWARD martingale, with `0<=Q<=1`. EPM makes
its deterministic-time value a function `w_t(Z_t)` of untagged phase. At
actual source stops its value is defined by the actual conditional future
kernel, not by an arbitrary extension of an ordinary-time Borel version.

Conditional Jensen and the reverse contraction identity give

    E|B_t-Q_t|^2
       <=E|B_t-B_T|^2=H(t)-H(T)<=L.                     (OVR3.2)

For a fixed positive moderated convolution and a fixed finite receiving
annulus, SPR3's current stability and (OVR1.3) therefore imply

    int_0^T |T_A(I)-T_A(Q_t)|dt <= C_(h,A,T) sqrt(L).     (OVR3.3)

The same ORIGINAL latent coefficient and actual prior occur on both sides.
The constant is independent of derivatives and radial complexity. For
nonmoderated positive observations one may instead use BCI2's compactness
argument to obtain qualitative convergence as `L->0`; no quantitative
denominator estimate is asserted in that generality.

This is an information-source-paid conversion to a bounded actual harmonic
readout. It is stronger than merely noting that `I` is close to a clipped
profile: its error uses `L=D(total)`, not the possibly larger initial-label
uncertainty. It does NOT imply that the frozen current of `Q` is its literal
physical martingale increment.

## OVR4. The true chronological terminal response has a source-paid budget

Use FPR's accepted/rejected score on a finite annulus `A`, with cap `2Lambda`
and bounded predictable weight `a`, `|a|<=1`. Then

    <S^a>_T <= B_A=2 Lambda T nu(A) almost surely,
    |Delta S^a|<=1.

Let `q_(B_T)^+` and `q_(B_T)^-` be FPR's TRUE postproposal conditional
terminal means, with the real future evolution in both branches. Since
`B_0` is initially measurable and `E[S_T^a|F_0]=0`,

    E int_0^T int_A a k [q_(B_T)^+-q_(B_T)^-]nu(dw)dt
        =E[(B_T-B_0)S_T^a].                             (OVR4.1)

Its absolute value is at most `sqrt(L B_A)` by (BEM2.1). Choosing the
predictable sign of the conditional response for `a` proves

    E int_0^T int_A k |q_(B_T)^+-q_(B_T)^-|nu(dw)dt
                          <=sqrt(L B_A).                (OVR4.2)

No same-time receiver value for `w_t` is needed; these are actual branch
conditional means as defined by FPR's predictable projections.

When the initial label is determined by the initial phase, `B_0=I`.
This holds for the two distinct spatial starting fibres in DSC. In that
case, because `I` is binary,

    E|B_T-I|=2 E[B_T(1-B_T)]=2L.                        (OVR4.3)

There is a sharper fixed-annulus bound

    E int_0^T int_A k |q_(B_T)^+-q_(B_T)^-|nu(dw)dt
      <=C L [sqrt(B_A log(e/L))+log(e/L)]               (OVR4.4)

for `0<L<=1/4`, with the zero case interpreted by continuity. To prove it,
put `chi=|B_T-I|<=1`, `d=E chi=2L`. The compensated bounded-jump score
has the Bernstein exponential estimate

    E exp(theta |S_T^a|)
      <=2 exp[theta^2 B_A/(2(1-theta/3))], 0<theta<3.

The probability density `chi/d` has entropy at most `log(1/d)`. Jensen's
entropy variational inequality therefore gives

    E[chi |S_T^a|]
       <=(d/theta)[log(2/d)+theta^2 B_A/(2(1-theta/3))].

Taking `theta` of order `min(sqrt(log(2/d)/B_A),1)` proves (OVR4.4).
This is SAP's bounded rare-error calculation applied to the ACTUAL terminal
posterior and the BEM information loss; there is no overshoot term.

## OVR5. Exact remaining obligation and a calibrated obstruction

Equations (OVR3.3) and (OVR4.4) pay two genuine conversions: replacement
of the frozen label by an actual bounded harmonic predictor, and the true
finite-proposal response of that predictor. The remaining difference is
FPR's chronological continuation term between a frozen noisy readout and
the genuine future response. It has not been estimated by either bound.

The observation variance faces in (OVR2.4) explain the gap precisely.
CPI2--3's actual finite-proposal calibration has `B_t=I`, hence `L=0`
and zero true chronological response, while its frozen current is positive.
There it is paid exactly by a decrease of `int V`, with no original-label
information loss. This is a sharp obstruction to deleting the variance
faces on the strength of EPM/BEM algebra alone. The calibration omits the
full stable floor and is not a target counterexample; CPI4 quantifies the
cost of restoring that floor for its sinusoidal hidden label.

The next concrete closing obligation is therefore to bound the signed
observation-variance face/transport combination on the actual full-floor
two-anchor family. The original `U` is still needed for FMC's microscopic
current reduction; the bounded terminal predictor has no proved global
sharp modulus. Neither changing its name nor replacing an ordinary Borel
value at a source by an unsupported point value pays this final difference.

