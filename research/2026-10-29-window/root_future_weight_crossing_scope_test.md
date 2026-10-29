# Future-weight Fourier smoothing alone does not pay a crossing trace

Date: 2026-10-29. Author: `/root`.
Status: explicit scoped calculation; independent audit requested.
This refines an inherited NONSTABLE diagnostic. It is not a new
stable law, a sharp-family construction, or a target counterexample.

Exact source read fully:
`coupling_cross_current_integrability_and_defect.md`,
`42f17fa58d28f910787dd53f6095a645b3133dbe` (CCD), with independent
audit `root_cross_current_defect_audit.md`,
`8a5f026100c5ad3645eab13be0f74c1d4e9f93e6`.
The current future-weight packet investigation motivated this test;
the calculation below is independent of its proof or status.

## FWC1. The same focusing law has a stronger future-weight bound

Use CCD4's exact law on [-1,1]:

    X_t=t Z+(t|t|/2)W,       V_t=Z+|t|W,

with independent Z,W and smooth compact probability densities f,g.
In particular f is bounded; its two separated support components
carry the immutable tags. Let H be ANY complex square-integrable
random variable on any enlargement of this probability space.
For every N>0,

    integral_(-1)^1 |E[H exp(iN X_t)]|^2 dt
                      <= (2 pi ||f||_infinity/N) E|H|^2.  (FWC1.1)

This includes every terminal path weight, with no independence
between H and the entire path. The exponent is one, stronger than
the positive exponent beta/(1+sigma)<1 in the actual-law packet
theorem. A translation puts the focus strictly inside positive time.

Here and below the Fourier convention is hat h(eta)=
integral exp(i eta z)h(z)dz, so the L2 Plancherel factor is 2 pi.

## FWC2. Proof with the weight and nonlinear time phase retained

Set h(z,w)=E[H|Z=z,W=w]. Conditional expectation gives

    integral |h(z,w)|^2 f(z)g(w) dz dw <= E|H|^2.

For fixed w, define

    F_w(t)=integral h(z,w) f(z) exp(iNt z)dz.

Since |f|^2<=||f||_infinity f, the function h(.,w)f belongs to
L2(dz) for almost every w. The exact observation is

    E[H exp(iN X_t)]
       =integral g(w) exp(iN t|t|w/2) F_w(t)dw.

Jensen in the probability measure g(w)dw, followed by Tonelli and
Plancherel in the variable Nt, gives

    integral_(-1)^1 |E[H exp(iN X_t)]|^2dt
       <=integral g(w) integral_(-1)^1 |F_w(t)|^2dt dw
       <=integral g(w) integral_R |F_w(t)|^2dt dw
       =(2 pi/N) integral |h(z,w)f(z)|^2 g(w)dz dw
       <=(2 pi ||f||_infinity/N) E|H|^2.

The factor exp(iN t|t|w/2) has modulus one before Jensen, so its
nonlinear time dependence has not been dropped from a Fourier
identity. The proof also covers an arbitrary restriction to a
subinterval, and multiplying the observation by a deterministic
unit-modulus time phase leaves its L2 norm unchanged.

By Hilbert duality, for every deterministic a in L2([-1,1]),

    E|integral_(-1)^1 a(t)exp(iN X_t)dt|^2
            <=(2 pi ||f||_infinity/N) integral |a(t)|^2dt. (FWC2.1)

These are uniform estimates over ALL square-integrable future
weights, not just estimates for a single initial tag.

## FWC3. The singular crossing defect survives unchanged

CCD5 takes independent opposite-tag paths and writes

    D_t=t(Z_1-Z_0)+(t|t|/2)(W_1-W_0).

Its derivative stays in [7/2,13/2], and its only zero is t=0.
For the nonnegative spatial approximate identity phi_epsilon,
the exact cross-current measures obey

    E[D'_t phi_epsilon(D_t)]dt
                         -> m_0 m_1 delta_0,

while the unweighted cross-density integral stays between
(2/13)m_0m_1 and (2/7)m_0m_1. The pointwise product of the tagged
densities is nevertheless zero. FWC1 changes none of these formulas.

The future-weight Fourier estimate also holds for the RELATIVE
position D itself. Indeed Z_1-Z_0 has a bounded probability density
after normalizing the two tag laws, is independent of W_1-W_0,
and D has the same displayed affine-in-Z structure. Apply FWC2
to those variables. Thus even the corresponding future-weight
estimate for the actual pair observable does not remove the
singular crossing measure in this diagnostic.

## FWC4. What this does and does not exclude

An unrestricted actual-law future-weight Fourier theorem is a real
strengthening: it gives oscillatory occupation control even for
terminal-event weights without falsely retaining the compensator
under a changed law. But that theorem by itself cannot be promoted
to uniform integrability of transverse crossing currents. The
stronger exponent one, the relative-process version, smooth initial
phase density away from the focus, low phase/spatial powers and
bounded velocity are still compatible with CCD's defect.

The example has a deterministic spatial atom at the focus and
bounded deterministic acceleration instead of the even stable
jump compensator. It therefore fails the full original stable/PTC
requirements. In particular it does not refute a combined argument
using actual projection nonconcentration, fresh product sources,
all stable scales, or the exact sharp-field martingale.

The concrete next obligation is to obtain a crossing or
coefficient-current estimate using one of those additional original
inputs. Merely inserting a future-event weight into the Fourier
estimate does not pay that interface.
