# Critical spatial Hölder hyperplanes have zero kinetic occupation

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: written auxiliary candidate, submitted for independent root reconstruction.
This strengthens CHE's little-critical-modulus conclusion to the full critical
Hölder exponent, with an arbitrary finite Hölder constant. It does not supply
regularity for the Borel conditional hyperplanes of PSH, and does not resolve
the unrestricted target.

## CHX1. Exact statement

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. Let (X,V) be an actual conservative
kinetic semimartingale on [0,T], adapted to a usual filtration, with

    X_t=X_0+integral_0^t V_a da,

zero symmetric-truncation velocity drift, no continuous velocity martingale,
and predictable increment-even jump density K_a(w) satisfying

    lambda |w|^(-d-sigma)<=K_a(w)<=Lambda |w|^(-d-sigma).

The coefficient may depend on the whole past. No phase density or initial
moment is assumed. An additional receiving-jump/reset component of bounded
total rate q is allowed; its jumps are forbidden in the short escape event.

Put p=1+sigma and eta=1/p. Let n(t,x) be a deterministic Borel unit vector
field, and c(t,x) a deterministic finite Borel scalar field. For one compact
radius B, suppose for every t and x,y in B_(B+1),

    |n(t,x)-n(t,y)|+|c(t,x)-c(t,y)|<=H |x-y|^eta,                (CHX1.1)

where H<infinity. There is no time regularity assumption. Then for every
fixed t in (0,T],

    P(|X_t|<=B, |V_t|<=B, n(t,X_t).V_t=c(t,X_t))=0.             (CHX1.2)

Consequently the same set has zero time occupation, including under any
stopping of this actual law. Countably many compact patches and countably
many fields with finite local critical Hölder constants can be exhausted.

This is a statement about exact hyperplanes. A quantitative tube modulus
does not follow from the reverse-martingale step below alone; CHX6 separately
supplies a uniform qualitative modulus by compactness.

## CHX2. A conditional single-jump escape event

Write r=delta^(1/sigma), s=t-delta. Conditionally on F_s, fix any unit vector
e and any real b. They can be arbitrary F_s-measurable choices. For every
sufficiently large fixed M, there is a constant c_*>0 such that, for all
delta>0, an event A in the filtration enlarged by the independent jump marks
described below satisfies

    P(A | F_s)>=c_* M^(-sigma),                                (CHX2.1)
    |e.V_t-b|>=3Mr/4 on A,
    sup_(s<=u<=t)|V_u-V_s|<=2Mr on A,
    |X_t-X_s-delta V_s|<=2M delta^(1+1/sigma) on A.             (CHX2.2)

Here the sufficiently large lower bound on M and c_* depend only on
d,sigma,lambda,Lambda. For the optional rate-q receiving component require
also q delta<=1; c_* remains independent of q. The assertion concerns the
original actual law; no independent future kernel or Markov property is used.

Proof. Put A_0=Mr, choose the sign j in {-1,1} so that

    |e.V_s-b+j A_0|>=A_0,

and put W=B(j A_0 e,A_0/8). A deterministic lower-bound channel on W is

    J(w)=lambda |w|^(-d-sigma) 1_W(w).

Conditionally on F_s, its rate is a deterministic number a_J with

    c_0 lambda A_0^(-sigma)<=a_J<=C_0 lambda A_0^(-sigma).

Mark original jumps using independent uniforms and thinning probability
J(w)/K_u(w). This only marks the original path and gives selected intensity
J(w)dw du. It does not replace the original continuation. The extension by
independent marks can be used throughout; conditioning back on the original
filtration preserves the resulting lower bounds.

Choose a cutoff a=epsilon A_0 with 0<epsilon<1/4. The total rate of original
jumps larger than a is at most

    L=C_(d,sigma) Lambda a^(-sigma).

Let A_large be the event of exactly one original jump larger than a during
(s,t], that jump being a selected J jump, with no additional receiving reset.
The compensator upper bound gives the conditional survival bound
P(no such large jump up to u | F_s)>=exp[-L(u-s)]. After a first selected
jump at u, the corresponding conditional future survival bound is
exp[-L(t-u)]. The additional reset hazard increases L to L+q. Compensation
at that first selected jump therefore gives

    P(A_large | F_s)>=a_J delta exp[-(L+q)delta].                (CHX2.3)

This bound is valid for predictable adaptive rates: it uses bounded-hazard
survival before and after the selected stopping time, not a conditional
Poisson assertion about all original jumps. For example the survival bound
itself follows by the standard stopped-count exponential, or by the scalar
integral inequality for a counting process of intensity bounded above by L.

Let M^a be the compensated original small-jump martingale with |w|<=a,
started from zero at s. Evenness makes every finite annular compensation
drift zero, so on A_large and on absence of resets,

    V_u-V_s=M^a_u+1_(u>=tau) W_tau,

where tau is that unique large-jump time. Its conditional quadratic bound and
Doob's inequality give

    P(sup_(s<=u<=t)|M^a_u|>A_0/8 | F_s)
       <=C_1 Lambda delta a^(2-sigma) A_0^(-2)
       =C_1 Lambda epsilon^(2-sigma) M^(-sigma).                (CHX2.4)

Choose epsilon first, so that C_1 Lambda epsilon^(2-sigma) is smaller than
one quarter of c_0 lambda exp(-2). Next choose M large enough that
C Lambda epsilon^(-sigma) M^(-sigma)<=1. With q delta<=1, (CHX2.3) is at
least c_0 lambda exp(-2) M^(-sigma). Subtracting (CHX2.4), with no independence
assumption, leaves (CHX2.1) for

    A=A_large intersect {sup |M^a|<=A_0/8}.

The selected jump differs from j A_0 e by at most A_0/8. The endpoint
projection error from the small martingale is another A_0/8. Thus the signed
choice gives |e.V_t-b|>=3A_0/4. At every intermediate time the velocity
increment has size at most A_0/8+9A_0/8<2A_0. Integration yields the final
position estimate. This proves the escape lemma.

For clarity, even if sigma<=1 the possibly infinite first absolute moment
at infinity causes no difficulty: above a fixed positive cutoff there are
only finitely many jumps on a finite interval, and the symmetric annular
compensation is zero. The compensated small-jump part is square integrable.

## CHX3. Freeze the terminal-time field and escape its graph

Fix t>0 and s=t-delta, and set x_c=X_s+delta V_s. Define

    e=n(t,x_c),  b=c(t,x_c)

when x_c belongs to B_(B+1), and choose any fixed defaults otherwise. These
are F_s-measurable, because physical t is fixed. Apply CHX2.

Let E_t be the event in (CHX1.2). On A intersect E_t, for delta small enough
that 2M delta^(1+1/sigma)<1, the endpoint and the position estimate imply
x_c in B_(B+1). Therefore (CHX1.1) and the ENDPOINT velocity bound give

    |e.V_t-b|
      <= |n(t,x_c)-n(t,X_t)| |V_t|
          +|c(t,x_c)-c(t,X_t)|
      <= (B+1) H |X_t-x_c|^eta
      <= (B+1)H (2M)^eta delta^(1/sigma).                     (CHX3.1)

Using |V_t| here, rather than |V_s|, avoids an unproved initial-velocity
bound. Choose the fixed M further so that

    (B+1)H (2M)^eta <3M/4.                                   (CHX3.2)

This is possible for EVERY finite H because eta<1. Then CHX2.2 contradicts
(CHX3.1). Hence A and E_t are disjoint, and for all sufficiently small delta,

    P(E_t | F_(t-delta))<=1-c_* M^(-sigma)  a.s.               (CHX3.3)

This is the additional ingredient absent from a one-shot unconditional
slab bound: the conditional upper bound is separated from one uniformly
as delta decreases to zero. The probability may be extremely small as H
increases, but remains strictly positive for each fixed field.

## CHX4. The conditional gap forces zero terminal probability

The original velocity has no jump at any fixed deterministic t, since its
jump compensator has time marginal dt. The same holds for bounded-rate
receiving resets. Position is continuous. Therefore E_t is measurable with
respect to F_(t-) modulo a null set: replace V_t by V_(t-) and use X_t=X_(t-).

Along any sequence delta_k down to zero, Levy's upward conditional-expectation
theorem gives

    E[1_(E_t) | F_(t-delta_k)] -> 1_(E_t)  almost surely.

Combining this with (CHX3.3) yields 1_(E_t)<=1-c_*M^(-sigma), and hence
P(E_t)=0. Fubini then proves zero occupation. Stopped occupation is a
submeasure of the unstopped occupation, so stopping introduces no extra
trace issue at this step.

## CHX5. Consequences and remaining obligations

In the PSH setting, the singular part of projected occupation has conditional
velocities supported on a Borel affine hyperplane. If that singular part is
carried by a countable collection of patches on which the normal and center
extend to fields satisfying (CHX1.1), it vanishes. Thus the prior little-critical
condition o(r^(1/(1+sigma))) can be replaced by finite critical Hölder norm.
In dimension one this excludes a conditional monokinetic graph with that
critical spatial regularity and arbitrary Borel time dependence.

The source hypotheses give no such countable critical-Hölder covering of an
arbitrary measurable conditional hyperplane. Lusin continuity alone supplies
neither the critical modulus nor its extension with a finite constant. Even
absolute continuity of one projected law would not by itself give overlap of
two tagged laws. Accordingly the exact kinetic Hölder target remains open.

The direct argument provides qualitative exclusion. Uniform quantitative
covariance-determinant tails require a uniform tube estimate; that is a
separate compactness step, supplied qualitatively in CHX6 below, not silently
obtained from (CHX3.3).

### CHX5a. Critical control along one sequence already suffices

The following extension was proposed by `/root` during reconstruction and
checked by the author. Suppose (CHX1.1) is replaced by a uniform nondecreasing
spatial modulus omega with

    liminf_(rho->0) omega(rho)/rho^eta <infinity.               (CHX5a.1)

Choose H<infinity and a decreasing deterministic sequence rho_k down to zero
such that omega(rho_k)<=H rho_k^eta. Choose the same fixed M as in CHX3, and
put delta_k=(rho_k/(2M))^(sigma/(1+sigma)). Then CHX2's position deviation is
at most rho_k, while its terminal projection escape is at least
(3/4)2^(-eta)M^(1-eta)rho_k^eta. The field error is at most
(B+1)H rho_k^eta. The choice of M separates these two constants. The uniform
conditional gap therefore holds along delta_k, which is all the upward
conditional-expectation theorem needs. Thus CHX1.2 also holds under (CHX5a.1).

The sequence is a property of the one deterministic field's uniform spatial
modulus; it is not selected from the future path. A merely continuous modulus
need not satisfy (CHX5a.1).

## CHX6. Uniform qualitative tube modulus under compact family data

For the original stable law without additional resets, fix also a positive
initial moment exponent beta<min(1,sigma), an initial moment bound M_beta,
and 0<tau<=T. Consider all actual laws satisfying CHX1 with

    E(|X_0|^beta+|V_0|^beta)<=M_beta,

and all fields with the SAME critical spatial constant H on B_(B+1). There
exists a function omega_*(r) decreasing to zero as r decreases to zero,
depending only on d,sigma,lambda,Lambda,B,H,tau,T,beta,M_beta, such that

    sup_(law,field,t in [tau,T])
      P(|X_t|<=B, |V_t|<=B,
                  |n(t,X_t).V_t-c(t,X_t)|<=r) <=omega_*(r).   (CHX6.1)

No explicit decay rate is asserted. The same conclusion holds with one fixed
Gaussian receiving-reset generator of finite rate and fixed covariance, with
dependence on those fixed reset parameters. More general reset families would
need their own compactness assumptions; bounded rate alone does not control
their receiving tails.

Proof by contradiction. If (CHX6.1) fails, choose r_j down to zero, laws Q_j,
fields n_j,c_j, and deterministic times t_j in [tau,T] with the displayed
probabilities at least a>0. Pass to a subsequence with t_j->t_* in [tau,T].
Only the spatial fields n_j(t_j,.) and c_j(t_j,.) are now relevant. The unit
normal fields are bounded and equicontinuous. Positive tube probability
implies that for each j there is at least one x_j in B_B with
|c_j(t_j,x_j)|<=B+1, after discarding finitely many r_j>1. The common spatial
modulus therefore bounds c_j(t_j,.) on all of B_(B+1). Arzela--Ascoli gives
uniform convergence on its closure to fields n_*,c_* with the same modulus;
the limiting normal remains a unit vector. No time compactness of the fields
is asserted or needed.

The stable upper bound and the initial moment bound give compact containment
and Aldous tightness of the velocity paths, and tightness with continuous
limits of their integrated positions. Retain the relaxed control measures
for the even multipliers in [lambda,Lambda], as in LSP4. Smooth compact phase
tests pass to the limit: their generators are jointly continuous in phase
and the weak-star multiplier, small jumps below epsilon have uniformly
bounded second-moment contribution C epsilon^(2-sigma), and the control time
marginal is dt. Localization and these bounds preserve the martingale
identities. The resulting actual limit law has predictable even stable bounds,
zero symmetric-truncation drift, and no extra continuous velocity martingale.
This is exactly the actual-law compactness mechanism spelled out in LSP4;
it does not require convergence of pointwise kernels or a common Markov law.

Under a Skorokhod representation, evaluation at t_j converges to evaluation
at t_* because the limiting velocity has no jump at the deterministic time
t_*, and the limiting position is continuous. The fixed Gaussian reset
operator, if present, is continuous on bounded smooth tests and has fixed
receiving tails, so it passes in the same manner and still creates no
deterministic-time atom.

On any subsequence realizing the compact tube events, the uniform field
convergence and r_j->0 force

    |X_(t_*)|<=B, |V_(t_*)|<=B,
    n_*(X_(t_*)).V_(t_*)=c_*(X_(t_*)).

Equivalently Portmanteau applied to these closed shrinking constraints gives
that this limiting event has probability at least a. CHX1, applied to the
time-independent fields n_*,c_* at t_*, says its probability is zero. This
contradiction proves (CHX6.1).

## CHX7. Critical eigenfields give a qualitative determinant tail

Consider the stopped PWI geometry with alive velocities |V|<=B, a positive
observation-time strip [tau,T], positions in B_B, uniform compact-family data
as in CHX6, and uniform PWI divergence bound D. Write C_v(t,x) for conditional
velocity covariance. Suppose for every kappa>0 there are unit fields n_kappa
and centers c_kappa having the SAME critical spatial Hölder bound H, and on
E_kappa={det C_v<kappa} they obey

    c_kappa=E[n_kappa.V | t,x],
    E[|n_kappa.V-c_kappa|^2 | t,x]<=kappa^(1/d).               (CHX7.1)

These are additional conditional-field regularity hypotheses, not consequences
of the original kernel bounds. Conditional Chebyshev and CHX6 yield

    mu(E_kappa intersect ([tau,T] x B_B))
       <=T omega_*(r)+T kappa^(1/d) r^(-2).

Taking r=kappa^(1/(4d)) gives a uniform quantity tending to zero. PWI4a and
PWI5 then give projected uniform integrability on this observation region.
The PWI divergence bound remains that of the complete stopped occupation;
no spatial-boundary divergence is introduced by restricting the final
estimate. A small initial time strip can separately be paid by its duration.

This extends the saved little-critical/log-improved proper classes to full
critical Hölder eigenfields, qualitatively. It still gives no determinant
tail for arbitrary Borel conditional eigenfields and no unconditional
same-clock tagged overlap theorem.

## Sources actually inspected

- `limiting_spatial_label_partition_20261027a.md`, blob
  fc5d60fc9df3e06617f88ccbd0804a31ef7549d0, complete statement and proof.
- Its independent reconstruction, blob 732702fccfbfc8ec4d5ee874bb50fe1282d67573.
- `projected_singular_velocity_hyperplane_20261027a.md`, blob
  cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07, complete statement and proof.
- `projected_weighted_compensated_integrability_20261027a.md`, blob
  1d762b3b0f152ea96e8d4ef8a0125599f144223c, complete statement and proof.
- `critical_modulus_conditional_hyperplane_exclusion_20261027a.md`, blob
  c2b937db0c4377900be9f8954382ca8ccc81aa7e, complete statement and proof.

CHX1--CHX4 use only the displayed actual-law characteristics and elementary
counting-process/semimartingale estimates. PSH is used only for CHX5's stated
application to a singular projected component.
