# Audit of the paid Bessel supersolution and its lower boundary debit

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: BND27 v1, blob a4aef614305a92f05e037910e5e8cd9f69ee95dd
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction.
 The reviewer authored the pressure-payment dependency PJD27 and its
 full-feature extension PJF27, but did not author BND's band-flux or
 product-edge calculation. Complete SEE27 and BND27 sources were read.
SCOPE_CHECKED_AND_NOT_CHECKED: Same-law Young signs, full retained damping,
 positive-band integration, zero-noise normal flux, functional nonclosure
 example, and q=1 product-edge covariance forcing. No boundary closure,
 general-row moment estimate, renewal source, or target theorem checked.
VERDICT: NO_GAP_FOUND
```

This is a scoped mathematical audit, not formal verification. SEE27's
own observation theorem has a separate audit by alternative_route.

## 1. The fixed-width physical sign and retained work

At the SAME immutable original-color prior, PJD gives
Pcal<=A_epsilon R+B_epsilon J with both A and B bounded by Bbar.
SEE gives Q=-L_nu R>=0. The exact pressure contraction obeys
|T|<=sqrt(2 Pcal Q), hence

    |T|<=delta Q+Pcal/(2delta).

With delta=2Bbar, this is at most 2Bbar Q+(R+J)/4.
The complete immutable physical ledger is

    -partial_t R<=T+2C_L R-J/2.

Substitution and multiplication by minus one give exactly

    partial_t R>=2Bbar L_nu R-(2C_L+1/4)R+J/4.

Thus both the parabolic sign and the favorable remaining quarter of
the FULL work are correct. The coefficient is a nondivergence operator
coefficient; differentiating it would create a different equation.
No term has been estimated on a refitted prior.

PJD states compact projected birth as an input. BND is sound within
that scope. BAM27 separately removes this spatial support premise
for the conditional moments on the unchanged genuine product source;
that extension is not needed to validate the frozen BND wording.

## 2. Finite-band integration keeps the adverse flux

For a(epsilon)=2Bbar, use w=epsilon^(1-nu)/a and
q=epsilon^(1-nu)partial_epsilon R. Then

    w a L_nu R=partial_epsilon q.

Consequently the band integral has boundary q(epsilon_c)-q(epsilon_f),
not the reverse difference. SEE gives

    partial_epsilon q=-2epsilon^(1-nu)EpsilonEnergy.

The boundary difference is therefore adverse and cannot be discarded.
All integrations are justified at fixed positive noise by the finite
moments and bounded relative kernel derivatives in PJD/SEE. An
integrated-in-physical-time formulation uses the actual endpoint band
risks; it does not claim differentiability beyond the fixed-strip
distributional ledger.

The limiting band weight behaves as epsilon^(1-nu+eta), so bounded
R makes it integrable near zero exactly when nu<2+eta. This controls
the band mass only. It supplies no bound on

    q(0+)=2 int_0^infinity epsilon^(1-nu)
                                      EpsilonEnergy(epsilon)d epsilon.

The known global square-function weight is epsilon, a different
weight. Finite energy at that weight neither forces zero q(0+) nor
ensures its physical-time integrability. BND records this distinction.

## 3. The nonclosure example has the declared limited meaning

For the Cauchy observation of two equal atoms at +/-a_0 with an
independent common velocity receiver, the slope is zero. Directly
integrating the binary posterior gives

    R_*(epsilon)=epsilon/[4 sqrt(a_0^2+epsilon^2)].

Its derivative at zero is 1/(4a_0), while

    R_*''(epsilon)=-3a_0^2 epsilon/
                          [4(a_0^2+epsilon^2)^(5/2)]<0.

Therefore its constant-in-time version with the calibration J=0
satisfies the scalar supersolution for every positive a(epsilon)
and nonnegative killing coefficient. It has a positive coarse value,
vanishing fine value, and finite logarithmic-scale integral because
R_*(epsilon)=O(epsilon) at zero. This verifies the claimed failure
of those scalar inequalities plus the logarithmic fine budget to
force a positive zero-noise risk.

The source explicitly calls this a functional calibration. A frozen
spatial product law is not a solution of the actual kinetic evolution
on a positive physical strip. It therefore does not refute native
communication or the original target.

## 4. The discarded q=1 covariance equation is exact

For the constant original row, eta_D(v) is proportional to g_D(v)^2.
The natural off-diagonal intensity satisfies

    eta_D(v) Q(v,v')
      =C g_D(v)g_D(v') |v'-v|^(-D-sigma),

which is symmetric. With finite velocity moments as assumed here,
the common eta_D receiver is stationary and centered. At a genuine
product birth, after the positive spatial observation,

    moment(V)=0, moment(I V)=0,
    moment(V tensor V)=m Sigma_eta,
    moment(I V tensor V)=m_1 Sigma_eta.

The collision contribution to each first-velocity moment vanishes by
that same stationarity. Physical transport gives derivatives
-Sigma_eta grad m and -Sigma_eta grad m_1. Since
m c=moment(I V)-p moment(V) and c=0 initially, its derivative is

    m c_t=-Sigma_eta(grad m_1-p grad m)
         =-m Sigma_eta grad p.

This proves BND6, with projection onto observed coordinates when
needed. It explains exactly which actual moment equation the frozen
calibration fails. For a general base-dependent row there are
additional actual force/pressure terms; BND does not drop them.

## Frozen supporting material

- PJD27 v1: `7c4456fac3bac84b92c570fd5897ce467114bdbb`, complete
  projected pressure payment and retained physical ledger.
- SEE27 v1: `bba22b78d98bab5da37db48fb3fcd6a37c871b9a`, complete
  observation extension, endpoints, energy and normal-flux proof.
- ZAF26 v2: `d2c5c15fb8a85feff665ae64adb598835bb55ad9`, immutable
  ordinary affine collision identity.
- NML v2: `4e3c82f3e99140dcb5623cce6f500514d923e758`, fixed ambient
  moments and same full natural law.

The exact remaining obligation is native control of the lower-noise
flux or a joint kinetic/noise estimate retaining the lost covariance
forcing. The frozen candidate does not assert either one.
