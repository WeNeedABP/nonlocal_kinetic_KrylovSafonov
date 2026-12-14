# The own-output Gaussian posterior row is approximately source-feasible

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **BPS37**.
Status: proved same-prior source comparison with a vanishing fixed-stage
error. It does not make a transported contact row feasible or bound the
raw optimizer's shadow price.

## 1. Exact actual-law inputs

Use NPR37, `potential_native_polynomial_base_and_hopf_lax_rates.md`,
exact `f4f9911ab892b00430116eb2e4d469c0ef4f462a`, audited at
`05ec776382e8ff35afef634583b3c8425895919e`; and the actual VSL37 law,
`potential_powered_cap_source_law_and_chain_birth.md`, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`. The exact rough-row
distinction is RCD37, `445f86586419687d3687c5f6a24e4fb1b6f72060`,
audited at `fbac3e00ba3dc07146bae90978323880661bb3d1`.

Fix a closed positive elapsed-time and observer-age band. All native
classical fields, their compact supports, the fixed exponent alpha,
and a positive covariance matrix band are chosen before p. The actual
prior `mu=mu_p` may vary with p and has fixed mass M. Let

    Gamma=p Sigma, P=K_Gamma*mu,
    pi_y(dz)=K_Gamma(y-z)mu(dz)/P(y),
    qbar(y,w)=int q(z,w)pi_y(dz).                       (B1)

The original row q is even and lies in the fixed box `[a_0,b_0]`.
Thus qbar is even and in exactly the same box. No regularity of q is
assumed. The symbol pi_y in this note is a base posterior probability,
not the material price pi used in NPP and the obstacle notes.

For each native slot let `v=u^alpha`. Its actual source constraint is
written with an explicit generator convention as

    Yv(z)+(1/2)int q(z,w)delta_(Lw)^2 v(z)nu_sigma(dw)
       >=-F_p(t)+delta_v J_v(z)+rho_v B_alpha(z).       (B2)

Here the forcing is a scalar, the original full-curvature and chain
birth functions are unchanged, and the source inequality holds at
mu-almost every z. This is sufficient for B1. The inactive-source
inequality is automatic from VSL's retained background row; equivalently
one may assume B2 on the whole original state space. The same q and
qbar are used simultaneously for both native slots.

## 2. Uniform posterior concentration at its own output

Let K be a fixed compact neighborhood of the union of native cap
supports. NPR supplies constants `c,Q,r_0>0` such that
`mu(B(y,r))>=c r^Q` for y in K and small r, uniformly over the actual
selected rows. Therefore

    P(y)>=c p^((Q-n)/2),        y in K.                (B3)

The Gaussian numerator outside an ordinary phase ball obeys

    pi_y{|z-y|>r}<=C M p^(-Q/2)exp(-c_1 r^2/p).       (B4)

This uses only the total mass of mu in the numerator, and retains all
unbounded original sources. For every fixed exponent B>0, choose a
fixed sufficiently large D_B and put

    r_p=D_B sqrt(p log(1/p)).                          (B5)

For sufficiently small p, B4 is at most `C_B p^B`, uniformly over y
in K. The constants depend on the already fixed field/time/matrix
bands but not on the actual row or law annuli. A full-support or density
claim stronger than NPR is not used.

## 3. Full-stable continuity of the fixed native source functions

Write `beta=sigma/2` and `eta=1-beta>0`. If f is globally phase
Lipschitz, bounded, and has bounded physical velocity Hessian, then
for phase points y,z in the relevant coordinates,

    |delta_(Lw)^2 f(y)-delta_(Lw)^2 f(z)|
                          <=C min(|w|^2,|y-z|).        (B6)

The first bound uses the two physical Hessians, and the second uses
four phase-Lipschitz differences. No mixed or second spatial derivative
is required. Integrating the minimum over the complete stable measure
gives, for `|y-z|<=1`,

    int |delta_(Lw)^2 f(y)-delta_(Lw)^2 f(z)|nu_sigma(dw)
                                  <=C|y-z|^eta.       (B7)

The bound follows by splitting at `|w|=sqrt(|y-z|)`; both constants
`1/sigma` and `1/(2-sigma)` are finite for the fixed order. At greater
separations the integral is bounded by the fixed full-curvature norm.

Apply this to u and v. It immediately bounds the modulus of J_v.
For the chain birth use its exact paired identity

    B_alpha=L_1 v-alpha u^(alpha-1)L_1 u,               (B8)

with the same symmetric reference measure and generator convention.
Equation B7, boundedness of the two reference generators and the fixed
Lipschitz coefficient `alpha u^(alpha-1)` give the same `eta` modulus
for B_alpha. Finally let omega_Y be the fixed global modulus of
continuity of Yv, or a uniform modulus for the two slots on the band.
Its existence is part of the fixed classical-field scope; it is not a
new uniform modulus across different native approximations.

## 4. The own-output source estimate

Average B2 under pi_y. Subtract the desired source expression at y.
The material error is at most
`omega_Y(r_p)+C pi_y{|z-y|>r_p}`. The physical error is bounded by
b_0 times B7 averaged under the same posterior. The original J_v and
B_alpha terms have the same modulus by section 3. Consequently

    Yv(y)+(1/2)int qbar(y,w)delta_(Lw)^2 v(y)nu_sigma(dw)
      >=-F_p(t)+delta_v J_v(y)+rho_v B_alpha(y)-epsilon_p,

    epsilon_p=C[omega_Y(r_p)+r_p^(1-sigma/2)+p^B] ->0.  (B9)

The estimate is uniform for active y in K and for both native slots.
Outside the active supports, qbar still has the original background
lower bound, so VSL's automatic inactive constraint remains valid.
Thus B9 can be used with one scalar error on the entire state space.

This is a finite-p estimate on the original actual prior. It averages
the original source jets before comparing the fixed smooth fields.
It does not average a source action under an independently resampled
history, nor declare the posterior itself to be a physical process.

## 5. The exact optimization cost is still an additional gate

At a one-active scalar knapsack source, let the original raw value be
`V(c)=sup{int r A_raw: 0<=r<=Q_row, int r d<=c}`. If qbar violates
the original capacity by at most epsilon_p, and lambda>=0 is an
optimal original dual multiplier, the dual supporting line gives

    V(c)>=int rbar A_raw-lambda epsilon_p.              (B10)

This statement is immediate also from the literal dual inequality
`int rbar A_raw<=lambda(c+epsilon_p)+Q_row int(A_raw-lambda d)_+`.
The source price, derivative of v and generator normalization must be
the same ones as in B2 when converting the scalar error to capacity.

Alternatively, if an original reference row has an actual uniform
source margin delta_*>0, mixing it into qbar with weight
`theta=epsilon_p/(delta_*+epsilon_p)` restores exact feasibility.
The raw value cost on a finite annulus is at most

    theta (b_0-a_0) int |A_raw|nu_sigma.               (B11)

The note does NOT bound lambda, the full raw absolute current, or their
small-p growth. Thus neither B10 nor B11 is asserted to vanish merely
because epsilon_p does. Positive receiving terms and large dual shadows
cannot be discarded to make that conclusion.

Finally, B9 is a source inequality at the OWN output y. In RCD/SMR the
row `qbar(Y,w)` is subsequently averaged under a colored Euler law
whose typical Y may be a finite contact displacement from its source z.
Equation B9 does not transfer feasibility from Y to z. That transported
source/row comparison and the actual selected-current payment remain
open. A law built from posterior-averaged controls would require its own
construction and source-error accounting; none is substituted here.
