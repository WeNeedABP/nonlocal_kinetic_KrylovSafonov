# Audited local support implementation and first continuum calibration

Date: 2026-11-15 UTC. Implementation: /root/lag_flux.
Mathematical interface: SCM, jointly identified with /root; its written
proof and exact Fejer norm argument are owned by /root.
Status: exact code independently audited; one nonstationary multimode
search profile now has a complete continuum source certificate.
The unrestricted target remains open.

## 1. Exact implementation and its audit

The complete certifier is
`../code/lag_cauchy_local_support_certificate.py`, v1 blob
`38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`. It uses the already audited
integer-dyadic FRC and IRC backends. Its independent implementation audit is
`../audits/alternate_audit_adaptive_full_cauchy_support_implementation.md`,
blob `d1649847394fc8a45fbf513b0f0e9f4d8e236e17`, verdict
**CHECKED / NO_GAP_FOUND** in the stated exact finite-profile scope.

The proof source is
`full_cauchy_support_minorants_and_adaptive_global_source_certificates.md`,
SCM v1 blob `0adbb77f8c0710be778bb1c5fb348eadb143bc0d`, with independent
mathematical audit blob `87c5d59784d13cf695b90508f3f87bafea7426ec`.
No numerical search feasibility is used as a premise for the certificate.

The certifier accepts the same exact finite Fourier/Bernstein profile as
IRC, together with `local_support` settings. It covers the entire
[0,1]_t times [0,1]_(u=x/L) times [-1,1]_v box. At each parameter-box
center it constructs a complete adaptive mark partition, uses exact
signs on certified cells and zero on unresolved cells, and forms both
signed full-band support branches. No small mark or physical tail is
removed.

It retains coefficient cancellation in every center derivative through
the requested Taylor order p, including the derivative of the physical
factor v in v f_x. Its currently implemented order p+1 remainder uses
the support-uniform bound

    N(D^alpha f_t)+Lambda_0 N(|D_v|D^alpha f)
        +N(D^alpha f_x)+alpha_v N(D^(alpha-e_v)f_x).

This follows from |beta_s(m)|<=pi|m|/R and |v|<=1. It is more
conservative than recomputing each support's combined remainder
coefficients, but is valid uniformly. For an all-even Taylor monomial,
the code uses its nonnegative interval [0,r^alpha] instead of a
symmetric interval; its sign can improve the upper bound safely.

Every active parameter leaf always has a bound. Refinement replaces
one complete leaf by its exact two-child partition, and the output
checks the total volume 2. A budget stop returns the current complete
leaf maximum. Optional source lower bounds retain their exact center
witness even after that witness's parent box is split. The global norm
uses the minimum of the existing coefficient bound and SCM's exact
rational Fejer reconstruction bound, applied to all time controls.

## 2. Independent mixed calibration

The self-test result is
`../results/lag_local_support_certificate_self_test.json`, blob
`450bd151420060a89b33aafc6ab8489b11ae9ac7`. Its nonzero transport test
uses f=t sin(2pi x), whose exact source supremum is sqrt(1+4pi^2).
The full continuum certificate gives an upper bound below 7 from
36 parameter leaves. The zero profile and a complete all-tail velocity
mode multiplier are also checked.

The separately saved mixed profile is

    f(t,x,v)=t sin(2pi x)+cos(pi v/4),
    lambda_0=1, Lambda_0=3, R=4, L=1.

Its complete inverse source supremum is exactly

    sqrt(1+4pi^2)+pi/(4sqrt(2)).                    (LSC1)

Indeed on |v|<=1 its mark polynomial has constant positive sign, so
A=(pi/4)cos(pi v/4). Maximizing over the spatial phase gives
sqrt(1+4pi^2 t^2 v^2)+(pi/4)cos(pi v/4). This increases with t and
|v| on the comparison box. For the latter assertion, the positive
derivative is bounded below by
4pi^2 |v|/sqrt(1+4pi^2), whereas the magnitude of the negative cosine
derivative is at most pi^3 |v|/64; the first coefficient is larger.
The endpoint limits therefore give LSC1.

The exact input is
`../results/lag_local_support_mixed_profile_input.json`, blob
`a49b135a87204afcef88baedafea7b7ead5eb321`; its result is
`../results/lag_local_support_mixed_profile_certificate.json`, blob
`64d24a10e084703c1882661fe48389753cdef1b0`.
The output proves M<=2, H<=7.46511795887660703463563, and the
interior oscillation lower bound 0.530330085889910643300633 using
30 parameter leaves. The independent reviewer fully recomputed this
result, apart from irrelevant elapsed-time metadata.

## 3. First certified nonstationary multimode search profile

The root's frequency-2 candidate has physical spatial period L=1/2,
velocity period 8, velocity degree 4, spatial degree 3, and Bernstein
time degree 4. The exact rational export, rather than the binary
floating LP vector, DEFINES the profile used in the certificate.

The certificate input is
`../results/lag_local_support_root_frequency2_input.json`, blob
`8bf22bd0f5ef96b84b131dbcc326198e223a2118`. Its tuple is fixed at

    d=1, sigma=1, lambda=1/pi, Lambda=16/pi.

The audited code gives the following directed bounds:

    ||f||_(L_infinity(D)) <= 1.06456039276337820846590,
    ||h||_(L_infinity(Q)) <= 0.248882802555783193333821,
    |f(3/4,0,0)-f(3/4,1/4,0)|
                           >= 1.00000000000038099338320.

The true Euclidean separation is 1/4. Consequently

    Delta/(||f||+||h||) >= 0.761357631273414168867098.          (LSC2)

The full support certificate reached its requested upper target H<=1/4
after 1,880 complete parameter leaves, 3,744 box evaluations and
431.4200821109989 measured execution seconds. All unresolved mark
signs were retained with coefficient zero: 3,524 such cells remain
across the final parameter leaves. They enlarge valid supports; none
is discarded. Every final leaf passes the source target. The source
lower bound from evaluated centers is zero, so this output does NOT
prove that the exact optimal source vanishes.

The norm uses an exact 48 by 64 control grid with the rational
reconstruction factor (48/42)(64/56)=64/49. The output includes
every relevant input/code hash, the complete leaf box partition,
each support sign partition, and both branch Taylor/remainder bounds.

## 4. Complete evidence is saved losslessly

The compact result is
`../results/lag_local_support_root_frequency2_certificate.json`, blob
`ffed3bc98c2afe05f4d4aec93d94f6ac44049891`. The complete 8,532,367-byte
JSON payload, including all leaves, is preserved losslessly as
`../results/raw/lag_local_support_root_frequency2_full_certificate.json.gz`,
blob `7491e8feeb03f83c3f8d556647a5b9150364d066` (708,430 bytes).
Decompression was checked byte-for-byte before writing the compact
summary. The complete uncompressed payload has

    Git blob: 6df1860ae6b4763aa334db67d80669efa8a9d9d4
    SHA256: 9a23d05acb346ca585103660a563ac1b853b738690bbcd8fcbe03655daff0f92

The compact result repeats these bindings. The certifier itself emits
the complete JSON; compression changes only its stored representation.

## 5. Exact research scope and next use

This is a genuine classical finite-scale example with a proved complete
source bound, rather than a source-grid diagnostic. Its kernel may be
taken as IRC's explicit global measurable full-class selector. The
unchanged smooth f and its exact bounded residual directly satisfy
the target's classical interface; no weak-law existence bridge is used.

It is not a countersequence. The current fixed time/velocity degrees
are closed asymptotic classes by TCG, and this particular mark support
resolution has a common library of at most 256 bands. FSG constructs
an alternative finite-band row attaining the same certified bound,
so HHC also applies with its additional fixed factor budget. These
facts are consistent with every bound above.

A genuinely asymptotic experiment must grow the relevant temporal,
velocity and mark complexities while retaining the same original
ellipticity tuple and certifying every full time/phase source norm.
RBA supplies an exact relative full-mark comparison with B=O(M_v)
after one fixed contrast enlargement. None of these architecture
conditions proves that such an experiment will defeat a positive
Holder exponent, or pays the separate native source/transport
obligation in the proof route.
