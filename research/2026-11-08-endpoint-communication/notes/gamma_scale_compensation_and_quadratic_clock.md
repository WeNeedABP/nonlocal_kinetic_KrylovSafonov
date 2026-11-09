# Exact Gamma scale compensation has a Sobolev clock constraint

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: GSC.
Status: **exact source/scale identity and necessary clock constraints; independent audit requested.**
The original target and the signed temporal estimate remain open.

## 1. The concrete question

VSC, `variable_smooth_complement_finite_positive_clock.md`, frozen blob
`a17ac2810883eba6b28662007a690e74e66a2593`, retains the extra derivative
when its observation width H changes. Its literal-birth current bound
at the matched scale is still critical. One might try a broader width,
make the nominal birth bound integrable, and cancel that observation
derivative with an actual additive source.

For the Gamma-stable family this cancellation is EXACTLY realizable.
The calculation below also gives a necessary restriction: bounded
stable-row capacity forces `H(r)^sigma=O(r)`, and finite quadratic
likelihood cost strengthens this to `H(r)^sigma=o(r)`. Thus this
particular exact cancellation cannot support a width broader than the
kinetic copy scale down to zero.

All statements concern every `d>=1`, `0<sigma<2`. Constants may depend
on d, sigma and the fixed original structural interval. No spatial
regularity of the original row is used.

## 2. Two different Gamma kernels and their exact relation

Normalize the isotropic stable probability densities p_t by

    Fourier(p_t)(xi)=exp(-t |xi|^sigma).

Fix a shape parameter `a>0`. Define the Gamma-stable smoothing kernel
and the unit-shape resolvent kernel by

    Gamma_(a,H)=int_0^infinity p_(u H^sigma)
                      u^(a-1)exp(-u)/Gamma(a) du,

    R_H=int_0^infinity p_(u H^sigma)exp(-u)du.       (GSC1)

Both are even probability measures, with densities away from their
possible integrable central singularity. Their Fourier transforms are

    Fourier(Gamma_(a,H))=(1+H^sigma |xi|^sigma)^(-a),
    Fourier(R_H)=(1+H^sigma |xi|^sigma)^(-1).        (GSC2)

Let `H:(0,r_0]->(0,infinity)` be locally absolutely continuous and
nondecreasing, with `H(r)->0` as r decreases to zero. Put

    c_H(r)=a sigma H'(r)/H(r)>=0.

Differentiating GSC2 proves, as distributions in velocity and for
almost every positive r,

    partial_r Gamma_(a,H(r))
       =c_H(r)(R_(H(r))-delta_0)*Gamma_(a,H(r)).     (GSC3)

The same identity follows on smooth compact tests by the Gamma
integral; Fourier transforms make its sign and normalization explicit.
The source kernel is R_H, not Gamma_(a,H) itself, except when a=1.

In particular the changing scale is a finite-rate additive jump
generator at each positive r. Its rate is c_H. This is stronger than
an unspecified signed scale-selection term, but it does not make its
integrated clock finite.

## 3. Genuine source capacity

There are structural constants C,c>0 such that

    R_H(w)<=C H^sigma |w|^(-d-sigma),

    R_H(w)>=c H^(-d)  when H<=|w|<=2H.              (GSC4)

For the upper bound, use the stable upper tail estimate
`p_(u H^sigma)(w)<=C u H^sigma |w|^(-d-sigma)` and integrate u against
exp(-u). For the lower bound, restrict u to [1,2] and use the positive
stable density on the resulting fixed annulus. These are bounds for a
fixed additive reference; they assert no physical transition-kernel
regularity.

Choose `c_*>0` so small that

    kappa_H=c_* H^(-sigma),
    kappa_H R_H<=lambda_* nu/2,
    nu(dw)=|w|^(-d-sigma)dw.                        (GSC5)

This is a genuine additive subchannel of every original row with lower
bound lambda_* nu. On each physical/copy diagonal `L=t+r`, mark this
channel at physical time s with width `H(L-s)`.

To add the source of GSC3 through a bounded nonnegative tilt of this
channel, the multiplier is necessarily

    g(r)=c_H(r)/kappa_(H(r)).                        (GSC6)

Assume `g<=g_0<=1`. This sufficient actual-law condition preserves a
fixed complete stable interval and, on a native TSC law, its strict
curvature margin as in MAS/MQC.

The relevant scale restriction is not just an artifact of this chosen
thinning. If the added source density `c_H R_H` is itself bounded above
by ANY fixed `C_0 nu`, the annular lower bound in GSC4 necessarily gives

    c_H(r)H(r)^sigma<=C_1.

Since

    (H^sigma)'=sigma H^(sigma-1)H'
                        =c_H H^sigma/a,

the zero-width endpoint implies

    H(r)^sigma<=C_1 r/a.                            (GSC7)

Thus no bounded stable-row addition can exactly compensate this Gamma
scale evolution with `H(r)^sigma/r` tending to infinity.

## 4. Exact cancellation in the copied source balance

At every positive terminal floor use the stochastic exponential of
`int g(dN-kappa_H ds)` along the WHOLE fixed-L protocol. Let rho be the
same weighted tagged population, with any independent joint kinetic
copy already applied. In the original-row convention its directed
source is exactly

    c_H(r)[rho *_v R_(H(r))-rho].                    (GSC8)

Now define the enlarged observation

    P=rho *_v Gamma_(a,H(r)).                        (GSC9)

In the direction `D=partial_t-partial_r`, differentiating the kernel
contributes the NEGATIVE of GSC3. Therefore the contribution from
GSC8 and the entire scale derivative cancel exactly:

    c_H[(rho*R_H-rho)*Gamma_(a,H)]
              -rho*partial_r Gamma_(a,H)=0.         (GSC10)

This identity holds separately for both tags. It is a linear
distributional identity before an information functional is applied.
It is not a cancellation obtained by deleting two positive bounds.

Only the additive source and scale-selection terms cancel. The
vertical-observation transport commutator remains, as do the original
full row, the independent-copy generator, and all source/endpoint
requirements. At orders at most one no global first moment of the
Gamma kernel is assumed; GSC10 is stated on smooth tests. Any global
spatial-current use must supply its own moment/output-cutoff argument.

## 5. A finite quadratic likelihood clock is exactly an H1 condition

For this actual source realization the quadratic clock is

    V=int_0^(r_0) c_H(r)^2/kappa_(H(r))dr
      =(a sigma)^2/c_* int_0^(r_0)
                                H'(r)^2 H(r)^(sigma-2)dr.

Set `y(r)=H(r)^(sigma/2)`. The exact identity is

    V=(4a^2/c_*)int_0^(r_0)|y'(r)|^2dr.             (GSC11)

If V is finite, y has its absolutely continuous H1 representative up
to zero with y(0)=0. Cauchy--Schwarz yields

    H(r)^sigma=y(r)^2
          <=r int_0^r |y'(u)|^2du=o(r).            (GSC12)

The o(r) conclusion uses absolute continuity of the integrable
function |y'| squared at zero. It is stronger than GSC7 and requires
no additional pointwise estimate of H'.

Under g<=1 and V<infinity, MQC's terminal construction applies to this
actual changing-radius channel. The likelihood has an L2 bound exp(V)
and a strictly positive terminal limit, using the convergent compensated
logarithm. Its complete row includes the added even source exactly
once. A deterministic positive floor is not inferred when the linear
clock is infinite.

The linear scale clock is in fact always infinite for this zero-width
endpoint:

    int_epsilon^(r_0)c_H(r)dr
       =a sigma log[H(r_0)/H(epsilon)] ->infinity.   (GSC13)

The finite quadratic clock is compatible with this divergence, but
only with the narrower scaling in GSC12.

## 6. A nonempty admissible example

Choose b>1 and, near zero, take

    H(r)^sigma=r/[log(e/r)]^b.                      (GSC14)

Writing ell=log(e/r), direct differentiation gives

    c_H(r)=a/r [1+b/ell],
    kappa_H=c_* ell^b/r,
    g(r)=(a/c_*)ell^(-b)[1+b/ell].                 (GSC15)

Thus g<=1 on a sufficiently small interval `(0,r_0]`. Extend H
constantly beyond r_0; its derivative, and hence the added source, is
then zero there. The continuous piecewise absolutely continuous width
has no population or observation jump at r_0.

Furthermore

    |y'(r)|^2=(1/(4r ell^b))[1+b/ell]^2,

so V is finite precisely in the displayed b>1 regime. The linear
clock still diverges. All assertions are compatible with genuine
source events and with the actual terminal likelihood construction.

## 7. What the calculation excludes

An often available smooth-birth estimate has the form
`C/[H(r)^sigma+r]`. A proposal to integrate this bare upper bound by
choosing `H(r)^sigma` much larger than r cannot simultaneously use
GSC3 as an exactly compensated scale evolution with bounded stable-row
capacity. Under finite quadratic cost the denominator is asymptotic
to r, by GSC12. The displayed bare bound remains nonintegrable.

This is not a lower bound for an actual signed information current.
Nor is every conceivable observation family represented by GSC1.
It excludes the stated Gamma scale-compensation shortcut and gives
its exact admissible construction, source identity and clock cost.
It does not pay the transport commutator, propagate a literal birth
score to descendants, or resolve the original target.

Frozen auxiliary inputs: GSB `cfb435dc4e0f691e35cec53661e0001c5776df42`;
MAS `52b04ca379551a62d9a52c362027edb4f80258ac`;
MQC `021621f312450332d6b11667fe54fc8842ccb0a0`;
VSC `a17ac2810883eba6b28662007a690e74e66a2593`.

