# Independent auxiliary audit: shell obstruction and scalar entropy route

Reviewer: `/root/nonlocal_bridge`, an actual separate worker. The reviewer
inherited the parent conversation and subsequently received a precise audit
request; this is not a fresh-context audit or formal verification. The exact
target in `checkpoint.md` remains unresolved. This file audits only named
auxiliary assertions, not the target theorem.

## Audit A — Jump-size-indexed posterior obstruction

```text
CANDIDATE_VERSION: dyadic_obstruction.md, git blob
  654519725300a4b2f78293feefec3067c0b01134
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent-worker direct reconstruction;
  inherited context; source file read in full
SCOPE_CHECKED_AND_NOT_CHECKED: DO1 and its stated limitations; no target PDE
  counterexample, no physical-time adjoint evolution, no full-target audit
VERDICT: NO_GAP_FOUND
ISSUES: none material within the stated auxiliary scope
MOST_FRAGILE_STEP_RECONSTRUCTED: exact posterior multiplier and shell sum below
SOURCE_AND_HYPOTHESIS_CHECKS: uses only the explicitly defined torus semigroup,
  Haar prior, Fourier modes, and elementary integrals
```

The annuli `[2^{-j},2^{1-j})` in absolute jump size are pairwise disjoint.
The coefficients remain in `[lambda,Lambda]`, are even in the increment, and
their periodic extension in velocity is an admissible kernel coefficient.
The torus Haar prior is invariant under the auxiliary convolution semigroup,
so the posterior denominator is exactly one; the numerator's cosine mode is
multiplied by `exp(-kappa h n_j^sigma)`.

In fact the energy has the exact, slightly stronger formula

\[
\mathcal E_N(h)=\varepsilon^2 C_\sigma
\sum_{j=1}^N n_j^\sigma e^{-2\kappa h n_j^\sigma},
\qquad
C_\sigma=2\int_1^2(1-\cos u)u^{-1-\sigma}\,du>0.
\]

This follows from the normalized-Haar identity
`integral (cos(n(v+w))-cos(nv))^2 dv = 1-cos(nw)` and the substitution
`u=n_j w` on each shell. Therefore

\[
\int_0^1\mathcal E_N(h)\,dh
=\frac{\varepsilon^2C_\sigma}{2\kappa}
\sum_{j=1}^N(1-e^{-2\kappa n_j^\sigma}).
\]

Every summand is at least the fixed positive number
`1-exp(-2 kappa 2^sigma)`. Thus the lower bound linear in N is correct.
The minimum-endpoint weight equals the original weight because `p_h=1`.
At spatial frequency zero, the triangular smoother has exponent
`(c/2)h|eta|^sigma`, so the same test indeed applies there.

The source correctly does **not** claim that the uniform prior solves the
physical adjoint equation with these coefficients. Its conclusion rejects
a parameter-only bound for this auxiliary diagonal posterior energy; it
does not reject an estimate using additional physical-time PDE identities.

## Audit B — N7 triangular smoothing, signs, and the minimum-weight path

The initial reviewed source version had blob
`de0cdc3692e34c35d91c06767a07176b446fc77b`; N7a/N7b were then expanded by
their author, and those additions were read separately. The final source
hash will be recorded when the scalar candidate is frozen.

**Current verdict: NO_GAP_FOUND for the displayed Fourier, measure, and
path calculations; analytic passage to the scalar entropy lemma is audited
separately below.**

With `m=exp(-Phi_h)` and Fourier transport `-xi . grad_eta`,

\[
T(S_hg)=S_h(Tg)+(\xi\cdot\nabla_\eta\Phi_h)(D)S_hg.
\]

Since `partial_r psi_r=-xi . grad_eta psi_r`, integration by parts gives

\[
\xi\cdot\nabla_\eta\Phi_h
=c\psi_0-\frac c h\int_0^h\psi_r\,dr.
\]

Thus the baseline `c A_0`, whose symbol is `-c psi_0`, combines with the
commutator into the positive diffusion generator `(c/h) integral A_r dr`.
The auxiliary derivative is

\[
B_h=\frac c{h^2}\int_0^h r A_r\,dr.
\]

Its jump measure is dominated by the flowed equation's uniform-mixture jump
measure, because `r/h<=1`. Both the sign and the direction of domination
are correct.

For the repaired path argument put `z_2=z_0+L_0w` and
`z_1=z_0+L_r(2w)`. Then `z_1-z_2=L_{2r}w`, and

\[
\min(p_0,p_2)(a_2-a_0)^2
\leq2p_0(a_1-a_0)^2+2p_2(a_2-a_1)^2.
\]

On integration, reverse the second edge from `z_2`, and change `2w` to the
jump variable in the first edge. If `E_r` denotes the one-sided coefficient
energy in direction `L_r`, this gives

\[
E_{0,\min}\leq2^{1+\sigma}E_r+2E_{2r}.
\]

Averaging over `h/4<=r<=h/2` gives coefficients
`2^{sigma+3}/h` on `[h/4,h/2]` and `4/h` on `[h/2,h]`.
The auxiliary mixture density is at least `c/(4h)` on both intervals;
the source's safe constant `32*2^sigma/c` follows. This argument requires
the same coefficient function a for every jump label. It does not repair
the independent-shell obstruction in Audit A.

## Analytic note — No first velocity moment is available for sigma<=1

The stable smoothing law generally has infinite first velocity moment for
`sigma<=1`. An unconditional integral of `|v|` against that law must not
be inserted into a commutator or transport-entropy justification.

There are valid replacements. For a compactly supported smooth test `phi`,
the Fourier/distributional commutator is justified first, and the result is
an identity of bounded functions. Once the smoother and its derivatives
are in L1, its right side belongs to C0:

\[
v\cdot\nabla_xS_h\phi
=S_h(v\cdot\nabla_x\phi)+D_hS_h\phi,
\qquad D_h=c\psi_0-(c/h)\int_0^h\psi_rdr.
\]

Here `D_h S_h phi` is expressed by the actual jump operators on the smoothed
test, rather than by a raw first-moment integral. Weak PDE testing can be
extended to `S_h phi` with cutoffs
`chi(v/R) chi(x/R^2)`: the transport cutoff error is `O(1/R)`, while the
function and its v derivatives tend uniformly to zero on the discarded
region. The latter fact controls the jump-operator cutoff error using its
small-jump second derivative and large-jump supremum bounds.

For a flowed density whose transport equation has an L1 right side, changing
variables to `x+tv` removes transport and gives the ordinary L1 chain rule.
The shear preserves Lebesgue measure. This establishes transport entropy
cancellation without a first velocity moment. Alternatively a truncated
entropy with derivative zero for `p<=1` has compact support after smoothing,
provided the relevant uniform-in-time decay is justified.

## Audit C — Scalar LlogL candidate

```text
CANDIDATE_VERSION: scalar_entropy.md, SE1, git blob
  0c7e28b9870ef0bb32525b593e8ad9dfa1e7be7c
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent-worker full read and direct
  reconstruction; inherited context and discussion with author; not formal
  verification and not an expert external review
SCOPE_CHECKED_AND_NOT_CHECKED: a priori LlogL bound for an existing narrowly
  continuous weak probability solution of the scalar adjoint equation;
  all beta in (0,2), arbitrary measurable scalar a in [lambda,Lambda], no
  moments, arbitrary initial probability; existence, uniqueness, Harnack,
  and the full target kernel family are not established or audited
VERDICT: NO_GAP_FOUND
ISSUES: no material gap found; two exposition refinements recorded below
MOST_FRAGILE_STEP_RECONSTRUCTED: parameter-rectangle entropy integration,
  minimum-weight path, and low-order weak commutator justification below
SOURCE_AND_HYPOTHESIS_CHECKS: self-contained written argument; no external
  theorem application beyond elementary Fourier/Lévy, measure convergence,
  convexity, and L1 chain-rule facts
```

The precise audited conclusion is: for the scalar kernel
`a(t,x,v)|w|^{-d-beta}`, every **already existing** narrowly continuous weak
probability solution of its forward adjoint equation has an occupation
density rho satisfying

\[
\int_0^T\int(1+\rho)\log(1+\rho)\leq C(1+T),
\]

with C depending only on `d,beta,lambda,Lambda`. The source does not claim
existence of that solution and does not apply the assertion to the full
jump-indexed kernel family.

### C1. Analytic kernel and weak-equation reconstruction

Splitting the smoothing law into bounded jumps and a compound-Poisson
large-jump part is valid. Removing the latter changes the characteristic
exponent by a bounded function. The small-jump exponent therefore retains
the coercive high-frequency lower bound. Its derivatives grow at most
polynomially: the first derivative uses `u sin(zeta.u)` and the finite
second moment; all higher derivatives use finite higher moments of bounded
jumps. The small-jump characteristic function is Schwartz, as is its
density. Convolution with the remaining probability law preserves the L1
norm of every density derivative. This proves the L1 bounds on `A_r g_h`
needed by the argument, not merely bounded pointwise derivatives.

The compact-test commutator and cutoff method described in the analytic
note above justifies the flowed equation for finite measures. The candidate
also has the required decay of the test's derivatives: derivatives of the
smooth kernel are C0, and their convolution with a compact test is C0.
The transport derivative of the smoothed test is C0 by the commutator.
Thus the cutoff passage does not use a nonexistent first moment.

For fixed h, both jump terms in the flowed density equation have bounded
L1 norms in physical time. After the measure-preserving shear `x+tv`, its
right side remains L1 and the density is absolutely continuous in L1.
The derivative of `Psi` is bounded on the density's fixed-h bounded range,
which supplies the entropy chain rule along those characteristics.

### C2. Scalar and variance reconstruction

For `p'>=p`, put `ell=log(1+p')-log(1+p)`. The possibly unfavorable cross
term in `delta(bp)*ell` is controlled by Young's inequality; its error
coefficient satisfies

\[
\frac{p^2\ell}{p'-p}\leq\frac{p^2}{1+p}\leq p.
\]

This verifies SE10, including its minimum-endpoint weight after swapping
the two endpoints. The path constant in SE11 was reconstructed in Audit B.

The variance regularization `Q_h^2/(p_h+delta)` is legitimate even though
the added constant has infinite total mass: the quotient is integrable,
its derivatives pair with L1 functions, and the ratios are bounded by M.
For positive delta and h away from zero, derivatives of the ratio have
the integrability needed for the jump identity. Integration in h followed
by dominated convergence at the endpoints and Fatou's lemma for the
nonnegative dissipation proves precisely SE12. A pointwise unregularized
derivative identity is not needed after this integrated inequality.

### C3. The entropy rectangle, reconstructed

Let `H_h(t)=integral Psi(p_h(t))` and let `F_h(t)` denote the auxiliary
coefficient variance dissipation. SE13, measure domination, and SE11 give

\[
\partial_t H_h\leq\partial_h H_h+C_0F_h.
\]

Integrating on `[0,T] x [epsilon,1]` gives

\[
\int_0^T H_\varepsilon(t)dt
\leq\int_\varepsilon^1H_h(0)dh
     +\int_0^T H_1(t)dt
     +C_0\int_0^T\int_\varepsilon^1F_h(t)dhdt
     -\int_\varepsilon^1H_h(T)dh.
\]

The terminal term is nonpositive and may be dropped. The variance term is
at most `C_0(M^2-m^2)T`. The two remaining terms are bounded by the kernel
supremum estimate and the integrability of `log(1/h)` at zero. This works
even for an atomic initial probability: no initial entropy is required.
It gives a bound independent of epsilon.

Approximate-identity convergence in the spatial variables, combined with
uniform integrability on each bounded spacetime set, forces the occupation
measure's limit to be absolutely continuous. Lower semicontinuity of the
nonnegative convex integral gives the same bound on the density. Spatial
escape does not affect this local absolute-continuity argument or the
global bound obtained by exhaustion.

### C4. Exposition refinements communicated to the author

1. For `beta<1`, the phrase "equivalence of norms" should be read as a
   finite-dimensional compactness or quasinorm comparison. The needed
   coercivity follows by continuity and positivity on the unit sphere and
   does not require the triangle inequality for an L-beta expression.
2. Strict positivity of the smoothing density has a short rigorous
   reconstruction. Split its infinitely divisible law into two independent
   equal-exponent halves. The half-law's density is positive near zero by
   Fourier inversion of its positive real characteristic function. Its
   support is all of phase space, since two separated shear directions
   span it and finite large jumps approximate arbitrary sums of those
   directions. Convolution of the half-law with its density positive near
   zero is therefore positive at every point. The denominator
   regularizations also make clear which estimates survive without using
   pointwise lower bounds on the density.

The author applied refinement 1, and the changed passage and final hash were
checked. Refinement 2 is the reviewer's reconstruction; the candidate's
original finite-jump support explanation was retained.
These refinements do not change the audited theorem or its constants.
The audit's favorable verdict is strictly auxiliary and does not upgrade
the exact target's unresolved status.
