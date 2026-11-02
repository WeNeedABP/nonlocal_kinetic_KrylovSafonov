# Independent audit of conditional additive-copy velocity moments

Date: 2026-11-02. Auditor: `/root/copy_current`.
Verdict: **NO_GAP_FOUND** in the stated additive-copy scope.

Read `trace_additive_copy_conditional_velocity_moments.md` in full,
frozen Git blob `de3bb457be277d25b7fa623c27209ab1cc588249` (CVM).
I separately opened the primary Hou--Zhang Theorem 1.1, equations
(1.12)--(1.14), and Remark 1.3 at arXiv:2410.18614v2 before relying on
this interface. Only its isotropic additive-copy case is used.

The angular integration is correct. On the large-velocity forward
hemisphere, projection lies inside the segment and the transverse factor
integrates to C(1+|x|)^(-(d-1)); its rescaled tail is u^(-1-sigma),
which is integrable. The backward hemisphere is smaller. The resulting
radial q-moment is finite exactly below q=1+sigma. The lower-density
tube has fixed transverse radius and longitudinal length comparable to
1+|x|, giving the required spatial marginal lower bound. At fixed x,
the full lower profile has velocity tail at least c_x |v|^(-d-sigma-1),
so q>=1+sigma truly diverges, including the endpoint. Kinetic and
amplitude scaling give the displayed conditional moment bound.

For the mean regression, the profile first gives a locally finite
tempered velocity-first-moment density and domination against every
Schwartz spatial test. For sigma<1 the projected negative-power integral
is bounded uniformly in eta by C h^sigma |xi|^(sigma-1), whose singularity
is locally integrable for every d>=1 and sigma>0. For sigma>=1 polynomial
growth suffices. The two Fourier derivatives therefore agree as
distributions, with ratio -(sigma+1)/(sigma h). Continuity obtained from
the locally uniform |v|-tail makes the resulting identity pointwise.

I also reconstructed the same regression independently from the copy
continuity equation, spatial scaling, and the absence of a nonzero
continuous radial divergence-free remainder; this is recorded in RFX2.
Both derivations retain the reflected sign. Conditional first moments
exist for all sigma, while global first moments and conditional second
moments are correctly distinguished. CVM supplies no moment or density
theorem for the original state-dependent physical process.
