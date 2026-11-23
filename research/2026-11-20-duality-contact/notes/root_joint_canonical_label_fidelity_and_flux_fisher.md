# JSF35 — Joint spatial fidelity and flux Fisher on the same canonical carrier

20 November 2026. Author: `/root`. **New scoped auxiliary theorem;
independent review requested.** The unrestricted target remains open.

This note pays the joint spatial-observation variance left open in AFV35
for one precise carrier: the same-envelope canonical normal image in
`d=1`, `1<sigma<2`. It uses SCT35's positive trace theorem and NLR35's
regular native mean label. It does not transfer the conclusion to an
arbitrary original path law or identify the canonical matrix current
with the original jump current.

Exact inputs:

* SCT35, `original_supercritical_canonical_sobolev_trace.md`, final v2
  `6fe74a9008a32a78b06bb04545ac60fce8fb1f97`, and its scoped audit
  `46e105ca8f5f52114036b1dfb0f628d07d49a206`.
* NLR35 v2, `envelope_native_union_label_regularization_v2.md`,
  `b0d6ac553343ed0379f9c8d77413c3eae95a96dc`, with audit
  `3d02a585c48f84cc861103ea543ebdf177ae1c92`.
* AFV35, `alternative_annular_flux_variance_and_normalization_debit.md`,
  `98b0ad988d3067d5c6462ea705ff83bdb84d5929`, with root audit
  `efa6f690765054914db996a09130629b3f55b52f`.
* SFM35, `alternative_small_mark_matrix_stein_and_gaussian_clock.md`,
  `cf32df9ddcd9239de485f8940848088c959eabf6`.

## 1. Compatible measures, labels, and local bounds

Let a range over a finite base measure space. In the native application
a includes time and the declared bounded feature parameters. At stage n
let `mu_(n,a)` be the SAME full-normal image of the SAME convex envelope
used to construct the centre mean label `b_n(a,z)`. Phase is `z=(x,v)`.

Assume the precise SCT hypotheses: all measures are supported in a fixed
compact K, their common total mass is `m_J=|J|`, and their paid original
local convex velocity curvature has budget

    E_n(a)>=0,                 integral E_n(a) da<=E_*.

They then obey, for every

    1-(sigma-1)/4 < s < 1,

the local trace inequality

    integral |u|^2 dmu_(n,a)
       <=C_s[1+sqrt(E_n(a))] ||u||_(H^s(R^2))^2.          (J1)

Let the actual bounded label at the original canonical contacts be
`ell_n(a,z)`. Assume

    ell_n=Tr_(mu_n)b_n,       |ell_n|,|b_n|<=B,
    integral ||b_n(a,.)||_(H^1(K^+))^2 da<=H_*,          (J2)

where `K^+` is a fixed open neighborhood with a positive margin around K.
The equality in J2 is an actual trace identity, not an assignment of
the centre label to an unrelated contact image.

NLR supplies J2 for the clipped actual native label `g(W_n)`. At a
canonical exposed contact every optimal mean-phase representation is
the point mass at that contact. SCT identifies the essential centre
limit with the actual label there. Its curvature budget is the NLR
same-envelope full-normal budget, obtained by the DKN source identity
with the positive union birth retained. The ordinary-centre H1 bound
is integrated over exactly the same time/feature base. Fixed c, delta,
normal and phase compacts, source legality, and native index order are
part of this application; no uniform assertion as c or delta varies is
made here.

Multiply b_n by one smooth cutoff equal to one near K and supported in
K^+. Denote the resulting bounded global H1 function by u_n. Its trace
on mu_n is still ell_n and its integrated H1 norm is bounded by a
constant times H_*. It is a legal predictor at any observed phase.

## 2. A quantitative trace-translation estimate

Put `gamma=2(1-s)>0`. Fourier translation and
`|exp(i xi.h)-1|<=C_s |xi.h|^(1-s)` give

    ||u_n(.+h)-u_n||_(H^s)^2
                  <=C_s |h|^gamma ||u_n||_(H^1)^2.      (J3)

For the fixed cutoff this is an ordinary global Sobolev estimate.
Applying J1 to the difference yields

    integral |u_n(z+h)-ell_n(z)|^2 mu_(n,a)(dz)
       <=C_s[1+sqrt(E_n(a))]|h|^gamma
                                  ||u_n(a,.)||_(H^1)^2. (J4)

The source occurrence of u_n in J4 is its SCT trace. The translated
occurrence may initially be defined by the same capacity convention;
after averaging h against a Gaussian it agrees with any Lebesgue
representative of u_n. Alternatively convolve u_n first, use J4, and
pass by J1. This avoids assigning arbitrary values on a polar set.

Let Z_e be any phase noise, independent of the source after its kernel
has been bounded above, with

    E|Z_e|^gamma<=C e^gamma.                             (J5)

For M>=1 split the base into E_n>M and its complement. On the first
part bounded labels and the fixed mass give cost at most
`4B^2 m_J E_*/M`. On the complement integrate J4 and use J2. Therefore

    integral da integral mu_(n,a)(dz)
             E|u_n(a,z+Z_e)-ell_n(a,z)|^2
       <=C/M+C_s(1+sqrt M)e^gamma.                      (J6)

No product integrability of E_n and the H1 norm was assumed: the split
is exactly what removes that unsupported requirement.

Choose `M=e^(-2gamma/3)` for 0<e<=1. This proves

    joint prediction error <=C_theta e^theta,
    theta=2gamma/3=4(1-s)/3.                             (J7)

Consequently EVERY exponent

    0<theta<(sigma-1)/3                                 (J8)

is available, with a constant retaining its distance from the endpoint.
This is a quantitative auxiliary trace/observation exponent. It is not
a Hölder exponent for the original target solution.

## 3. Actual-label Gaussian risk, including spatial observation

Let rho_e be a centred phase Gaussian with fixed kinetic shape

    Sigma_e=D_e Sigma_1 D_e,
    D_e=diag(e^(1+sigma),e),       Sigma_1>0.             (J9)

Its spatial/velocity correlation is retained. In particular
`E|Z_e|^gamma<=C e^gamma`, so J5 holds. At each fixed original base a
define

    P_(j,n,e)(y)=integral ell_n(z)^j rho_e(y-z)mu_n(dz),
    P=P_0,       b_mass=P_1/P,
    V_mass=P_2-P_1^2/P.                                 (J10)

The posterior minimizes square error. Use the predictor u_n(a,y).
Equations J6--7 give the SAME-CARRIER bound

    integral da dy V_mass(n,e)<=C_theta e^theta.         (J11)

The label in J10 is the ACTUAL label at genuine canonical contacts.
There is no intrinsic barycentric label variance left at those sources:
J2, not a claim about an arbitrary PFK image, removes that variance.
The observation genuinely blurs x. Thus J11 supplies, in this scope,
the premise that the velocity-only receiver competitor could not pay.

## 4. The normalized segment projections inherit the same spatial fidelity

Attach the unchanged original even row k_z(w), with
`lambda<=k_z(w)<=Lambda`, to each source record of mu_n. Let
`beta=2-sigma`. In one velocity dimension the scalar segment moments are

    Q_(j,n,e)(y)=integral mu_n(dz)ell_n(z)^j
       integral_(|w|<=e) k_z(w)w^2
          integral_0^1(1-r)rho_e(y-z-(0,rw))dr nu(dw).    (J12)

Write `Q=Q_0`, `b_flux=Q_1/Q`,
`V_flux=Q_2-Q_1^2/Q`. The normalizing factor is e^(-beta).

Again use u_n(y) as the predictor. To bound the error, use k<=Lambda
only in its nonnegative integral. The normalized integral of w^2 nu
over |w|<=e is a fixed finite constant. Under this probability mixture
the phase displacement is `Z_e+(0,rw)`, whose gamma moment is bounded
by `C e^gamma`. Equations J6--7 therefore prove

    integral da dy e^(-beta)V_flux(n,e)
                                    <=C_theta e^theta. (J13)

Every physical small mark and every source coefficient is retained in
the definition J12. The upper comparison is used solely for a positive
prediction-error estimate. It is not a replacement of the original
row in a PDE or a reassignment of source values to receivers.

For the Gaussian in J9, a vertical shift (0,rw), |w|<=e, has uniformly
bounded squared Cameron--Martin norm. Pairing w and -w therefore gives
the same lower bound as SFM:

    e^(-beta)Q_(0,n,e)>=c P_(0,n,e).                     (J14)

The constants depend on Sigma_1, the structural rows and sigma.
There is no assertion of a pointwise Gaussian upper bound.

## 5. Full-phase flux Fisher and annular production down to zero scale

Assume in addition that Sigma_e is C1 and increasing as a matrix. Put

    H_e=(1/2)partial_e Sigma_e>=0.

For example one may choose

    Sigma_e=[[A e^(2+2sigma), B e^(2+sigma)],
             [B e^(2+sigma), C e^2]],

with A,C>0 and
`(1+sigma)AC>((2+sigma)^2/4)B^2`. This gives both positive covariance
and positive H_e. Negative B, as used for a kinetic commutator, is
allowed subject to these explicit inequalities.

The source, row and label are held FIXED while e varies. Differentiating
J12 gives the exact full-phase heat operator `H_e:D_y^2` plus positive
annular moment injection. The same quotient calculation as AFV gives

    (partial_e-H_e:D_y^2)Vbar_flux
       =2 Qbar |grad b_flux|_(H_e)^2
          +Abar_e-(beta/e)Vbar_flux,                    (J15)

where Abar_e is the nonnegative new-annulus variance about the old
flux posterior. All terms are the same actual segment observations.

Integrate in phase and base, then in e. J13 pays the lower endpoint
and the complete normalization debit. Nonnegative dissipation permits
the limit e0 down to zero and yields

    2 integral_0^e1 integral Qbar |grad b_flux|_(H_e)^2
       +integral_0^e1 integral Abar_e
          <=C_theta(1+beta/theta)e1^theta.              (J16)

This is a full-phase auxiliary Fisher estimate, including spatial
directions, on the unchanged canonical-contact prior. It has no
logarithmic loss at zero observation age. A physical time derivative
of the prior is neither used nor inferred in this observation identity.

## 6. What is now paid and what remains

J11 and J13 pay true-original-label joint spatial fidelity for this
same-envelope canonical image. J16 supplies the associated full-phase
annular variance/Fisher budget. This goes beyond the velocity-only
AFV endpoint, but its strict scope d=1, sigma>1 is essential. CPO35
shows why a generic extension from H1 alone to the other dimensions
and orders would fail.

The constants are uniform in the native stage on fixed legal compacts,
curvature c and feature parameters; they need not be uniform as those
auxiliary choices change. The estimate decays in observation width,
not in the native failure parameter. It does not give a gradient trace
on the singular canonical current, remove its off-contact cofactor
matrix, or make the mean label binary on ordinary phase Lebesgue
measure. Nor does it turn the canonical image into an original kinetic
path law. Those distinctions remain necessary for using local kinetic
Aleksandrov or Hörmander arguments in a proof of the target.

The next concrete action is a same-carrier physical two-solution
identity connecting J16 to NMC/LPG's canonical current, with its
off-contact cofactor and true normal/time faces retained. A separate
transfer to actual original path laws would need its own proof.
