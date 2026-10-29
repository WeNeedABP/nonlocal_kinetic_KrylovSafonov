# Independent audit of the exact pair-shift residual coupling

Date: 2026-10-28. Auditor: /root/entropy_compatibility.
Source: `coupling_pair_shift_synchronous_residual.md`, Git blob
`e11e2f23c4a7406bc63c5767573781c1b118f447`.
Verdict: **NO GAP in the frozen/predictable generator construction and its stated scope.**
Generator identities below use an admissible test function, for example a
compactly supported C2 function. A power-tailed profile requires
`0 < alpha < sigma` for the displayed nonlocal tail integrals to be finite.
The two selected finite channels are symmetric together; each channel need
not be symmetric by itself. These are ordinary domain/wording qualifications,
not a process-level existence or barrier assertion.

## Marginals, residual, and compensation

The first channel has second-coordinate increment v=w+d. Changing variables
in its density gives `(lambda/2) min(ell(v-d),ell(v))`. The reflected channel
gives `(lambda/2) min(ell(v+d),ell(v))`. Their sum is exactly the same `j_d`
as for the first coordinate. Both terms are at most `(lambda/2) ell(v)`,
so `j_d <= lambda ell <= min(k_1,k_2)`. The synchronous remainder is therefore
nonnegative, and adding the selected, synchronous, and single-coordinate
excess kernels recovers both original rows exactly.

The first single-coordinate excess contributes `k_1-min(k_1,k_2)` to the
positive difference increment. The second contributes the reflected density
`k_2(-w)-min(k_1(-w),k_2(-w))`; evenness makes their sum exactly
`|k_1(w)-k_2(w)|`. Its upper bound is `(Lambda-lambda) ell(w)`, not
`2 Lambda ell(w)`. The combined selected pair is invariant under simultaneous
sign reversal, the synchronous remainder is even, and both excesses are even.
Consequently every standard symmetric principal-value or compensated
truncation has zero extra drift. No finite first moment at infinity is used.

## Selected rate and difference generator

For d>0, the larger of |w| and |w+d| changes at w=-d/2. Thus

    integral min(ell(w),ell(w+d)) dw
      = integral_{-infinity}^{-d/2} |w|^{-1-sigma} dw
        + integral_{-d/2}^{infinity} |w+d|^{-1-sigma} dw
      = 2^{1+sigma}/(sigma d^sigma).

Reflection handles d<0. Multiplication by lambda/2 gives the rate
`lambda 2^sigma/(sigma |d|^sigma)` for each selected channel. Their difference
increments are respectively -d and +d, hence their destinations are u and
2W-u. This proves PCS3 with the stated constant. Evenness of the unmatched
residual rewrites its generator as the integral of the symmetric second
difference `q_phi`; dropping its negative part and using the residual bound
proves PCS4.

## Homogeneous scaling and the remaining obligation

With beta=1/(1+sigma), a=alpha beta, and z=W/Y^beta,

    W partial_Y [Y^a phi(z)]
       = Y^{a-sigma beta} z [a phi(z)-beta z phi'(z)].

Scaling velocity increments and the selected destination by Y^beta gives
the same factor `Y^{a-sigma beta}` for both collision terms. This proves
PCS5. At a positive differentiable global minimum of phi, both displayed
collision terms are nonnegative and phi'=0, so strict negativity requires
z<0. For the translated power `|z+R|^alpha`, the transport term in the
incoming tail z<-R is positive of order `alpha R |z|^alpha`, whereas the
homogeneous collision scale is `|z|^{alpha-sigma}`. The stated obstruction
to that particular profile is correct.

Nothing here supplies the controlled negative profile, a construction near
the singular selected rate W=u, or the stopping/truncation limit. Those
remain explicit obligations. The audit does not upgrade a generator identity
into a complete coupling or a resolution of the repository's target.
