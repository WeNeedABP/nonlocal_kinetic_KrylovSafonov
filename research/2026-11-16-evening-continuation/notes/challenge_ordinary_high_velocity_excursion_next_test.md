# Next executable ordinary-law pressure test: rare high-velocity excursions

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: OEX26, version 2 (subsequent-result status supplement).
Status: proved generator asymptotic, with the original continuation plan
preserved below and reconciled with the subsequent results.

CURRENT STATUS: HVL26 now proves the conservative high-start path and
spatial semigroup limit requested in Section 4. HVE26 proves a genuine
all-dimensional ordinary rare-entrance WEAK submeasure limit.
OAF26 v2 separately proves a finite-D phase minorant in d=1,
3/2<sigma<2, and an ordinary fixed-gap failure of M_e<=C R.
The proofs are in the neighboring notes
`native_actual_high_velocity_excursion_semigroup_limit.md`,
`native_ordinary_rare_entrance_submeasure_limit.md`, and
`challenge_ordinary_fixed_gap_affine_pressure_failure.md`.
The UNPROVED labels in the preserved Sections 4--5 below describe
the v1 investigation state. They are superseded only to the extent
just stated. Ordinary damping comparison, signed-current control
and native communication remain open. No Holder counterexample
has been obtained.

This follows AFP26's completed SOURCE-only calibration. The next
question is whether the same fixed-gap remote spatial reward produces
a large affine residual-pressure/risk ratio under an ACTUAL positive-age
ordinary law, where X and V are no longer independent.

## 1. Fixed row and the proved generator statement

Use the SAME fixed original row q=1, stable measure
nu_d(dw)=|w|^(-d-sigma)dw, and natural ground

    g(v)=c_g<v>^(-m),    m=d+sigma.

Write L_1 for the full original stable generator in its paired/PV
convention, and

    L^g f=[L_1(gf)-f L_1 g]/g.

Put

    kappa_infty=(int_Rd g(u)du)/c_g >0.              (OEX1)

For every compact K contained in R^d\{0},

    L_1 g(Dv)/g(Dv) -> kappa_infty
                        uniformly for v in K.       (OEX2)

For every f in C_c^2(R^d\{0}), with f_D(u)=f(u/D),

    L^g f_D(Dv) -> -kappa_infty f(v)
                        uniformly for v in K.       (OEX3)

These are generator-test asymptotics only. The tests vanish near zero;
OEX3 by itself does not identify the destination of the missing mass,
prove path tightness, or establish convergence of a conservative law.

## 2. Full-tail proof of the potential limit

Choose fixed eta>0 smaller than one quarter of dist(K,0), and split
the receiving-variable integral for L_1g(Dv) into |u|<=eta D and
its complement.

On the first region there is no principal-value singularity.
For fixed u, uniformly over v in K,

    |Dv-u|^(-m)/g(Dv) -> 1/c_g.

This factor is bounded uniformly over the whole |u|<=eta D region,
with a K,eta-dependent constant. Since g is integrable, dominated
convergence gives

    int_(|u|<=eta D)
       [g(u)/g(Dv)]|Dv-u|^(-m)du -> kappa_infty.

The corresponding outgoing subtraction is at most C D^(-sigma):
the receiving region has volume O(D^d), its distance from Dv is
comparable to D, and the kernel has order D^(-d-sigma).

For the complementary region, first consider the symmetric local
mark ball |w|<=c_K D, with c_K fixed small enough to keep Dv+w
away from the origin. The Hessian of g on that segment is bounded
by C_K D^(-m-2), while g(Dv) is comparable to D^(-m).
Paired integration therefore gives an absolute bound

    C_K D^(-2) int_(|w|<=c_K D)|w|^2 nu_d(dw)
                        <=C_K D^(-sigma).

On the remaining marks |w|>c_K D with receiver |u|>eta D,
the ground ratio is bounded by C_(K,eta), and the complete stable
tail has mass O(D^(-sigma)). This also pays the outgoing term.
There is no omitted receiving region, and all constants are uniform
for v in K. These estimates prove OEX2.

In particular the positive far-velocity ground potential has a
nonzero limit. Replacing it by zero in a high-velocity approximation
would lose the principal return-to-bulk mechanism.

## 3. Full-tail proof for tests supported away from zero

For f as in OEX3 define on the scaled space

    G_D(z)=D^m g(Dz) f(z).

All G_D are supported in the SAME compact annulus away from zero,
and their C^2 norms are bounded uniformly in D. The full original
stable generator is therefore uniformly bounded on this family:
small marks use the second derivative and large marks use boundedness.

Exact stable scaling gives

    L_1(g f_D)(Dv)/g(Dv)
       =D^(-sigma) [L_1 G_D(v)/(D^m g(Dv))]
       =O_K(D^(-sigma)).

The denominator tends uniformly on K to c_g|v|^(-m)>0.
Use the exact ground identity and OEX2 to obtain OEX3.
The normalization is tied to nu_d(dw)=|w|^(-d-sigma)dw; no hidden
Fourier or Cauchy normalization constant is inserted.

## 4. Candidate path interpretation: not yet proved

OEX3 is consistent with a scaled high velocity v!=0 persisting until
an exponential clock of rate kappa_infty, then returning to scaled
velocity zero. It does NOT prove that interpretation.

A natural candidate limiting pair, started at scaled phase (x,v), is

    V_bar(s)=v 1_(s<tau),
    X_bar(s)=x+(s wedge tau)v,
    tau exponential of rate kappa_infty.

If convergence to this process were established on a fixed horizon,
the actual fixed-gap spatial harmonic reward would satisfy the
candidate limit

    U_D(t,Dx,Dv) ->
       E Phi(x+[(T-t) wedge tau]v),                  (OEX4)

or the corresponding fixed time-averaged expression.
The right side is generally nonlinear in v, which is the reason
an affine fit might retain a macroscopic error on a rescaled
ordinary tail component.

OEX4 remains UNPROVED here. A rigorous route must control the
process near scaled velocity zero, demonstrate tightness and
absence of mass escape, identify the conservative limit, and
justify the integrated-position/terminal-reward passage. The
away-from-zero generator convergence alone is insufficient.

One concrete way to attack that missing step is to separate actual
receivers |u|<=K from all others while the scaled sender stays in
a compact set away from zero. The first rate tends to
(int_(|u|<=K)g)/c_g; the unwanted receiver tail should then be
controlled as K grows. Small relative marks have scaled quadratic
rate O(D^(-sigma)) on that region. A return into |u|<=K must be
followed by an actual bounded-start natural estimate, not by
declaring scaled zero absorbing without proof.

## 5. The additional ordinary entrance-law obligation

Even a proof of OEX4 would not replace AFP's product source by the
ordinary law. That further step needs a quantitative actual entrance
submeasure, or a full rare-excursion limit, from the SAME compact-X,
eta-born ordinary process.

At a bounded actual parent velocity v_0, the exact large receiving
density has the elementary formal scaling

    D^(P_*) J(v_0,D du) ->
       [c_g/g(v_0)] |u|^(-2m)du,
    P_*=d+2sigma,

uniformly on compact receiver sets away from zero and bounded
parent-velocity sets. This is just a pointwise kernel calculation.
It is NOT yet a convergence statement for integrated actual paths.

A jump at physical time s<t, followed by persistence of a high
receiver Du, has scaled terminal phase approximately

    X_t/D=(t-s)u,     V_t/D=u.

Varying the actual jump age can therefore produce several velocity
blocks at the SAME remote scaled position. This is the potential
ordinary-law mechanism missing from the fresh-product argument.

The next executable task is to construct a positive actual
one-large-excursion submeasure with at least three such velocity
blocks and quantitative source-age weights. If the candidate future
reward in OEX4 is uniformly nonaffine on those blocks, then the
minimum affine L2 error on that submeasure would give an ordinary
risk/pressure lower bound without a posterior-density denominator.

The lower bound alone would still be insufficient for the desired
comparison. One must ALSO control the ordinary affine coefficients
or the integrated damping E[b^T Gamma_Q(V)b] under that same law.
At a product source this was paid by independence and a fixed
Sigma_eta; neither identity remains true after positive age.
The total conditional covariance, mean and large-velocity tails of
the ordinary prior must be analyzed rather than copied from AFP.

## 6. Exact relationship to completed work

RFP26 v2 f67e67480d9e9815382e05c13ab6a86faa0cd997 constructs the
actual fixed-gap terminal and time-averaged spatial reward.
AFP26 v1 4f729c9142cf22278f37aa93cb7effd100c28c0f proves the affine
risk/pressure/damping separation only at its literal product source.
ZAF26 v2 d2c5c15fb8a85feff665ae64adb598835bb55ad9 identifies the
ordinary residual-pressure gate. NML supplies complete actual
moments and stopping-time tails, but does not supply the entrance
law or conditional coefficient comparison requested here.

Only OEX2--3 are proved in this note. OEX4 and the ordinary
rare-excursion/affine-pressure conclusion are continuation tasks.
Even completing them would provide a one-color method calibration,
not a nondegenerate native communication counterexample or a
failure of every Holder exponent at a fixed target tuple.

Root and challenge_geometry identified the ordinary excursion
mechanism after checking AFP. This note records the exact next
action and prevents the formal high-velocity picture from being
misreported as an established law limit.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.

## Version 2 status reconciliation

Version 1, blob `be5996751ee88707cf1c429bb34c746be1411a80`, is preserved.
Only the header/current-status supplement and this version footer changed.
The full-tail generator proofs OEX2--3 and their root audit are unchanged.
Subsequent exact proof bindings are HVL26
`b4cb41e42319580b8af56a9bf74a7d56f3054fe2`, HVE26
`b2c463536e2c4fe906ec761c9166c6babe292dff`, and OAF26 v2
`276cefb0132555929a2162d4cd1ed17e960a2e15`.
The final source index supplies their separate scoped audits.
