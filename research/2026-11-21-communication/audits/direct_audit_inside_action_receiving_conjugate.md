# Independent audit of IAC36 v2

21 November 2026 UTC. Reviewer: `/root/direct_proof`.

**Verdict: NO_GAP_FOUND in the stated auxiliary full-original-row and
attained-contact scope.** This is not an audit of a complete native
communication theorem, and I18 supplies no arbitrary-law averaged
height source bound.

Candidate reviewed:

* `notes/particle_inside_action_receiving_conjugate_and_coercivity.md`,
  exact v2 blob `bdaaa2c025c1a3592b21c685b8b1f5d78bfa0c79`.
* Exact v1 `c97e3b7e820a8bf3f3ce93d7db9c62a7eb5492b0` is retained in
  `versions/particle_inside_action_receiving_conjugate_and_coercivity_c97e3b7e.md`.

I independently reconstructed the scalar minimization, its full-row
annular coercivity, the action scaling, the source/contact signs, and
the local transform diagnostic. Two precision amendments requested
during review are recorded below; neither changed the substantive
inequalities I3--I18.

## 1. Exact minimizer, convexity, and height-uniform estimates

For fixed U>=1, the derivative of the I3 objective with respect to Z is

    [-exp(-Z^p)+exp(-U^p-A)]/T_p(U).

It is strictly increasing on Z>=1. Its zero, when allowed by that
constraint, is `(U^p+A)^(1/p)`, and otherwise the minimum is at one.
This verifies I4 including its negative-A boundary branch. Multiplying
the separable WTA scalar minimization by exp(-A) gives I5 with its
entire constant term `(exp(-A)-1)(1+b_R)`; no independent receiving
choice was introduced.

The envelope derivative is I6. The two branches meet with the same
first derivative. On the interior branch,

    chi''/(-chi')=1-q/(U^p+A)>=1-q,

and on the boundary branch this ratio is one. There is therefore no
delta term of adverse sign at the joining point. Integrating the
inequality for `z=-phi'`, with z(0)=1, proves the exponential lower
bound in I9 in both directions. In particular for A<0 the integration
direction is reversed, giving `z(A)>=exp(-(1-q)A)` as required.
The tangent bound and the uniform negative floor follow separately.

I also checked the constants in the hazard bounds for arbitrary p>1.
The normalized tail integral is

    integral_0^infinity exp(-r)(1+r/U^p)^(q-1)dr.

It lies between `2^(q-1)` and one: Jensen applies to the convex
decreasing power, and U>=1 improves the lower bound. This proves
I2 and hence `b_R>=p`. The derivative bound I10 is uniform in U on
each bounded action interval, including the boundary branch.

## 2. Full original row and all action remainders

The direction of monotonicity is correct: because chi decreases,
an upper bound for the actual action increment yields a lower bound
for its receiving conjugate. Pairing uses only the original
increment-even row, with no sender regularity.

For the model pair `+zeta.w+B,-zeta.w+B`, convexity gives the lower
bound `2phi(B)`. Combining the tangent and floor estimates bounds
its possible negative part by

    C sum_j min(c_j |w|^(r_j),1).

Its full stable integral is finite and equals a structural multiple
of `sum c_j^(sigma/r_j)`. This pays all negative marks, including
the whole far tail, before any positive packet is used.

After the scale change `w=y/|zeta|`, the fixed cone
`1<=y_1<=2, |y|<=3` has uniformly positive paired affine gain. The
uniform derivative bound I10 preserves that gain under a small
dimensionless remainder. The original lower row lambda supplies
its positive mass. Choosing the remainder threshold small relative
to lambda/Lambda pays the complete negative bound and retains a
positive multiple of `|zeta|^sigma`. If a dimensionless remainder is
not small, its `c_j^(sigma/r_j)` term pays that proposed positive
multiple instead. This proves I12 without an assumption of small
contrast or a restriction on p other than p>1.

For a general A satisfying only I11, the theorem correctly permits
an infinite positive paired integral. For the classical nonnegative
action application, A(w)>=-C_h(z), so the positive side is bounded
on large marks; near zero the smooth paired expansion is integrable.
The two powers 2 and beta therefore both remain legal, even though
beta>2 and beta>sigma. No separate stable generator is applied to
the unbounded superquadratic action.

## 3. Actual receiving remainder and label scope

Writing the actual receiving transformed variable as

    Z=(1+epsilon F')exp(C'+theta_i),

gives the identity `exp(-A)Z=(1+epsilon F')exp(C+theta_i)`.
Substitution into the original F-tangent remainder gives I15
exactly. The physical constraint on Z is stronger than Z>=1; its
relaxation is favorable for the lower bound. No actual F' is replaced
inside another part of the proof by the minimizing Z_*.

The frozen-label assertion is limited to its declared plateau
contact. PLP36, independently audited in
`direct_audit_native_plateau_label_weighted_receiver_payment.md`,
blob `037df1745d6b083833a1ad42578e5218e19a8c33`, pays the entire
label-changing receiver discrepancy before applying the frozen-label
formula. Its derivative bound is valid for every fixed p>1, so no
unmentioned WTA contrast restriction is needed here. The ordering of
the bounded source level, multiplier, and native alpha remains an
essential premise.

## 4. Directed kinetic action and exact gamma scaling

The unit directed action is C2 and homogeneous of degree beta>2,
as proved in LKA36. Its Hessian bound gives the global remainder

    C K_gamma [|Z_0|^(beta-2)|delta Z|^2+|delta Z|^beta].

For a physical velocity mark, `|delta Z|=h^(-1/sigma)|w|`, which
is exactly I16. Raising the two coefficients to sigma/2 and
sigma/beta produces respectively

    C h^(-1) K_gamma^(sigma/2)
                       |Z_0|^(sigma(beta-2)/2),
    C h^(-1) K_gamma^(sigma/beta).

Since `C_h` is comparable to `K_gamma |Z_0|^beta`, both have the
common gamma factor

    K_gamma^(sigma/beta)=gamma^(-1),

and the first has the action power `1-sigma/2`. This verifies I17.
The curvature term need not vanish when the physical vertical score
does; the proof correctly retains it.

The directed-action sign is also correct. With h=T-t and both phases
moving by free transport, `D C_h=(gamma/sigma)|grad_v C_h|^sigma`.
Since the weight decreases in this cost, its material contribution
is the negative term stated in Section 5. The positive original-row
gain in I17 absorbs it for a fixed sufficiently small gamma. This
does not remove the curvature remainder `C/(gamma h)`.

## 5. Single-field contact inequality and its limitations

Fix a moving center z and let a be a genuine global minimizer in
the definition of R_h. The corresponding decreasing-weight function
of the original contact variable a has a global maximum there, so
its original jump generator is nonpositive. At an attained smooth
contact, adding free transport in a does not change the derivative
of its maximum value, because the a-gradient vanishes.

Combining that maximum inequality with the original source
`P F<=A` and I15--I17 yields

    -b_R D R_h
       >=-b_R epsilon A/(1+epsilon F_contact)
          +b_R(c_0-gamma/sigma)|grad_v R_h|^sigma
          -(C b_R/(gamma h))(1+C_h^(1-sigma/2)).

Division by the positive b_R, and `C_h<=R_h`, gives I18 with the
stated sign. This reconstruction uses the usual nonnegative source
bound A from the native setting. The assertion is exactly the
candidate's legal attained-contact/test scope; it is not a new
viscosity solution theorem for an arbitrary rough infimum and not
an averaged martingale source estimate.

Dropping the positive gradient and writing tau=log(1/h) gives an
ODE of the form `dR/dtau<=C(1+R^(1-sigma/2))+epsilon A h`.
Its allowed growth is `O((1+tau)^(2/sigma))`. This is compatible
with the crude native common-center lower growth `log tau`, so
the stated lack of closure is mathematically real. Increasing the
outer tail power p does not change the underlying minimizing R_h.

## 6. Local transform diagnostic and corrections

For the local minimum in I19, implicit differentiation gives

    j''(0)= [w''-(w''R')^2/(w''(R')^2+w'R'')]/w.

Consequently the division-free normalized expression is

    j''(0)/(-j'(0))
       =k_R w''/(w''-w'k_R),
    k_R=-R''/(R')^2.

The denominator is positive by the strict receiving-Hessian
assumption. This formula includes w''=0, in which case the numerator
is zero; when w''>0 it is the quotient displayed in the original
version. It is at most k_R. The values k_R=1 for logarithmic height
and k_R=(1-a)/(a(1+F)^a) for the stated power transform check.
The claim is properly local and is not an impossibility result for
all possible nonseparable receiving estimates.

The author incorporated two precision corrections before this audit
was frozen:

1. I19 now gives the division-free formula, avoiding division by
   w'' under a hypothesis that permits w''=0.
2. Section 3 now attributes its local integrability expansion to the
   model pair or a classical actual action, rather than to every A
   satisfying only the one-sided inequality I11.

Both amendments sharpen the written hypotheses; the scalar coercivity,
complete receiving payment, action estimate, and contact consequence
were unchanged. No complete target resolution follows from this audit.
