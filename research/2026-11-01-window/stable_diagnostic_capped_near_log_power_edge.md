# A uniform relative-power amplitude edge in the capped near-log regime

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: exact static comparison and normalization audit. No physical
rectangle or strict kinetic current estimate is asserted.

Inputs inspected in full:

- GLA `root_gaussian_logarithmic_amplitude_comparison.md`,
  blob `3962815a15a7b1a3b345b02273eb0acc0ad8e261`;
- PCH `../2026-10-30-second-window/age_power_coefficient_heat_potentials.md`,
  blob `6c2655ba1fcf8a13ef59bfcd09a990a66c2e76c0`;
- OCL `../2026-10-30-second-window/age_old_coefficient_linear_heat_identity.md`,
  blob `8001060d2abef3b0f6d9862c37370e3d6d745613`;
- SLR `../2026-10-30-second-window/age_smaller_lag_relative_power_absorption.md`,
  blob `47b750cb9772db968e6c5e93e914255e8ca267ff`.

## CNP1. Exact near-log comparison under the actual cap

Let finite positive priors satisfy nu<=K mu. After any common positive
observation let m,n be their densities, M,N their masses, and
R=1+n/m. Thus 1<=R<=1+K. For 1<p<2 set a=p-1 and

    phi_p(R)=[R^p-pR+p-1]/a,
    F_p=int m phi_p(R),
    F_log=int m[R log R-R+1]=F_psi(m,n).

Both scalar functions and their first derivatives vanish at R=1, while

    phi_p''(R)=p R^(p-2),
    phi_p''(R)/(R log R-R+1)''=p R^a.

Integrating the second-derivative comparison twice from one gives

    p F_log<=F_p<=p(1+K)^a F_log.                  (CNP1)

There is no lower-ratio problem: the augmented ratio R is at least
one. The same latent augmented numerator mu+nu must be used throughout.

If a log(1+K)<=c, the two entropies are uniformly comparable with factor
e^c. In particular, for K=1/h one may choose any
`0<a<=min(1/2,c/log(1+1/h))`. Applying GLA to comparable positive
Gaussian covariances Sigma1<=Sigma2<=kappa Sigma1 gives

    F_p(Sigma1)
      <=e^c(1+4kappa)F_p(Sigma2)
         +p e^c kappa k(1+2log2)(M+N).             (CNP2)

The near-identity CLA refinement replaces the first coefficient by
e^c kappa^b for any chosen b>1, with additive cost
`p e^c c_b k(kappa^b-1)(M+N)`. The power exponent p and the CLA
comparison exponent b are distinct parameters.

This does not contradict GAE's counterexample with fixed p and an
unbounded cap. It is a restricted, explicitly cap-dependent regime.
The argument also works with retained labels, provided their pair,
cap and preliminary observation are the same at the two amplitudes.

## CNP2. The mass baseline in normalization is exact

Write the raw augmented power as H_p=int m R^p. Then

    H_p=M+pN+a F_p.                                (CNP3)

Consequently an endpoint bound by C H_p, with C independent of a,
is a mass bound plus the SMALL term C a F_p. This fact must be used
before discarding conserved mass terms in a normalized physical
entropy calculation. Dividing an unnormalized entropy derivative by
a does not, by itself, decide whether a useful small endpoint factor
survives; the normalization of its auxiliary potential matters.

For example, if an actually proved normalized rectangle had a
coefficient potential bounded by C H_p and a scale-difference
telescope with a fixed coefficient, CNP3 and CNP2 would give a
mass debt plus C a e^c(1+4kappa) times the target F_p. That would be
absorbable for small a. This is a conditional algebraic statement:
it does not supply that rectangle, its source terms, or its telescope.

## CNP3. The inherited old-row obstruction survives this edge repair

PCH's recent coefficient potential H_p|A|^2 has heat curvature of
order one against H_p|grad A|^2, so its fine-edge normalization can
retain the structure in CNP3. The old convex barrier potential is

    F_old=H_p(1-|B|^2/C)^(-a).

Its useful old-gradient curvature has size a. The physical old-gradient
error also has size a before entropy normalization. Dividing by that
curvature cancels the desired factor. After normalizing the entropy,
the relevant potential is effectively `(F_old-M-pN)/a`; as a tends
to zero it contains F_log with an ORDER-ONE coefficient, together
with a bounded coefficient-dependent term. Neither CNP2 nor a small
choice of a makes that coefficient small. This is exactly the warning
already recorded in PCH5, now with the mass baseline explicit.

OCL's alternative linear potential Q=a H_p(C-B) has a more favorable
formal normalization: Q/a=H_p(C-B), so its bounded endpoint has mass
plus a times F_p, and its residual relative-Fisher debit has an extra
factor a. But Q is not heat monotone. Its exact identity requires a
MATCHING directional heat derivative. The finite directional
decomposition and kinetic polarization in OCL produce signed
covariance-box faces and parameter derivatives. The displayed bound
there is of size a H_p/eta before normalization, not an already proved
scale-difference telescope. GLA controls an entropy at a comparable
amplitude; it does not turn those signed faces into differences of
one monotone potential or remove their factor 1/eta.

Finally, SLR already supplies a different conditional repair of the
fine edge by smaller-lag iteration under a cap. Its remaining premise
is the complete physical rectangle. CNP therefore offers a direct
same-lag alternative in the near-log regime, rather than proving that
previously missing physical premise.

The exact next action is to derive a signed physical/auxiliary identity
whose coefficient potential has the CNP3 normalization AND whose
old-row faces or observation current form a genuine scale-difference
telescope. A generic positive H_p/r error does not qualify.
