# Independent audit of the growing quadratic displacement estimate

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Identifier of reviewed theorem: **GQL35**.

## Objects, scope and verdict

Current source:

- `notes/contact_growing_quadratic_logarithmic_displacement.md`,
  exact Git blob `dbdea3a62e34c72062c6db643eb04421d3bdcbfd`.
- Predecessor `807eebc2ed213d0e8d58ca08df2b16bf3e19fbcb`,
  preserved at `versions/contact_growing_quadratic_807eebc.md`.

The input envelope theorem is the already reviewed
`6f43b8bd441121bb327946470e9a6a07cb2aa831`; this auditor's complete
input audit is `ac33f13e35275f9292157babf78de6651e5710b7`.
The reference implementation is RCL35, exact
`1b815b16f48777651a9a0071bc06e16008e15cb1`, whose full statement and
proof were also read here.

**Verdict: NO_GAP_FOUND in the written auxiliary scope.**
The theorem gives vanishing quadratic displacement and paid full original
contact resources for a genuine-contact lift of one constant reference
law. It does not turn the contact lift into an original occupation,
provide total-variation overlap, or resolve the unrestricted target.
The distinction between a scaled deficit and unscaled original height
is preserved.

The only requested clarification was the exact native equation needed
for the absolute original drift corollary. The current version supplies
it explicitly and states that the one-sided G1 is insufficient.

## 1. General time-dependent quadratic identity

Let `p=z^T Q(t)z/2`, `Gamma=conv(p-G)`, and `U=p-Gamma`.
At any attained active representation with `sum theta_i y_i=z`,
the contact gradients of p-G all equal the supporting gradient xi of
Gamma at z. At a time differentiability point, freezing this representation
gives

    Gamma_t(t,z)=sum theta_i[p_t(t,y_i)-G_t(t,y_i)].

Consequently

    YU-sum theta_i YG(y_i)
      = -1/2 sum theta_i (y_i-z)^T
                       [Q'+B^T Q+QB](y_i-z).

The common-gradient terms cancel by the barycentric identity. This
derivation requires neither differentiable moving contacts nor a
face-by-face parameterization. The fixed positive minimum q_0 gives
the same compact attainment and local space/time regularity as the
input envelope theorem.

For `Q(t)=q(t0-t)Qbar(t)`, with `q'=v_q q` in elapsed time and
`Qbar'+B^T Qbar+Qbar B=0`, direct differentiation gives

    Q'+B^T Q+QB=-v_q Q.

Thus the sign of +v_q V_Q in G5 is correct.

## 2. Collision comparison and normalized cancellation

At a genuine contact, the full receiving gap has value zero at the
source and is nonnegative at every receiver. Therefore

    L_(k_i)G(y_i)=L_(k_i)U(y_i)-D_i.

The sharper collision estimate from the input theorem is applied before
replacing the actual averaged contact deficit e by delta:

    average L_(k_i)U(y_i)
       <=L_lambda U(z)+C_0 q^beta e^(1-beta).

Combining this with G1 and the quadratic identity yields exactly the
displayed upper inequality for `(-Y+L_lambda)delta`.
In this orientation `(-Y)q=v_q q`. Since q depends only on time,
the quotient rule gives

    (-Y+L_lambda)(delta/q)
       <= A alpha/q+C_0(e/q)^gamma-v_q(e/q)-H/q.

The entire variance term cancels against the derivative of 1/q because
`delta=e+V_Q`. The exponent identity `beta+gamma=1` is used
correctly. All gap and birth terms keep their favorable signs and their
actual original contact rows.

The scalar maximum is attained at
`a=(C_0 gamma/v_q)^(1/beta)`; substitution gives

    sup_(a>=0)(C_0 a^gamma-v_q a)
       =beta C_0^(1/beta) gamma^(gamma/beta)
                    v_q^(-gamma/beta).

This verifies G8, including the C_0=0 case.

## 3. Stopping, normalization and source integration

The reference runs backward in physical time with drift -Bz and the
constant stable row lambda. Its generator is the operator on the
left of G7. At a true exit time tau the frozen terminal variable is

    delta(t0-tau,Z_tau)/q(tau).

Continuing to change q after that exit would be a different variable;
the source note explicitly avoids that error.

Since `U>=G=exp(-alpha F/2)`, the initial expectation obeys
`E delta_0<=alpha C_H/2`. Stopped Dynkin and nonnegativity give

    E V_stop+E integral_0^tau H/q
      <=alpha C_H/(2q_0)
          +A alpha (1-exp(-l))/(q_0 v_q)
          +K h v_q^(-gamma/beta).

The last term equals `K h^(1/beta)l^(-gamma/beta)`.
This is exactly G9. For a subprobability initial law, replacing its
live mass by one in each nonnegative forcing integral is valid.
Every smaller horizon uses the same schedule and a smaller forcing
integral.

Multiplying by q_f proves G10. Since `q(tau)<=q_f` and
`q(r)<=q_f`, it controls the ordinary true stopped deficit and the
unweighted H integral. It supplies no value for a differently enveloped
field at an earlier exit.

The fixed-stage Dynkin justification is sound under the stated input
regularity: delta/q is globally bounded by 1/q_0, local C1,1 phase
regularity controls small marks, the complete large-mark tail is
integrable, and the constant generator commutes with convolution.
The affine drift commutator tends to zero on compact source regions.
The constant kinetic reference has a density at every positive time,
so the a.e. envelope inequality is sufficient; initial atoms retain
their actual initial value. Nonnegative H/q passes by Fatou.
All parameters, especially q_0>0, are fixed before this classical-stage
argument.

## 4. Contact transport cost and full resources

On the live subprobability at time r,

    sum theta_i |Qbar^(1/2)(y_i-Z_r)|^2
       =2 V_Q/q<=2 delta/q.

Taking the live expectation and dominating it by the true stopped
quantity proves G11. These are unnormalized live measures; a
conditional probability normalized by survival mass would require
dividing by that mass. The source's live-law interpretation is the
former, as in RCL35.

The lift preserves the phase barycenter at every source. Its quadratic
cost therefore tends to zero whenever E_alpha does. Integrating the
bound in time adds at most the factor h. The separate weighted
birth/gap estimate is already part of G9.

For the full exponential birth, the scalar inequality

    c-b-b log(c/b)>=(sqrt(c)-sqrt(b))^2

and 0<G<=1 imply `Gamma_k(G)<=4B_G`. This verifies G12 with
complete receiving marks. The revised exact native equation
`(-Y+L_k)G=-alpha G A_original/2+B_G`, together with
`|A_original|<=A`, gives the absolute drift estimate by the triangle
inequality. An arbitrary extra negative residual in G1 would not have
done so; this dependency is now explicit.

Under a genuine uniform floor G>=c_* at the live contacts,
`F<=2(1-G)/(alpha c_*)` gives the stated original-height bound
`2q(r)E_alpha/(alpha c_*)`. No structural bound for this expression
is inferred when q/alpha diverges.

## 5. Logarithmic choice and legal contacts

With q_f=alpha^(r_*), l=c log(1/alpha), and r_*+c<1,

    alpha/q_0=alpha^(1-r_*-c),
    h v_q^(-gamma/beta)
      =h^(2/sigma)[c log(1/alpha)]^(-(2-sigma)/sigma).

Both contributions tend to zero at fixed h. This verifies G14 and its
uniform-in-smaller-horizon quadratic cost conclusion.

Individual contact localization uses the smallest quadratic:
`|y-z|<=C q_0^(-1/2)=C alpha^(-(r_*+c)/2)`.
The legal classical source domain must contain this entire range before
the stage limit. The note keeps that obligation. For the specifically
listed native polynomial and logarithmic barrier terms, the displayed
alpha-weighted growth estimates on this ball are correct. Those tests
do not establish unspecified extensions or approximation errors, and
the note does not claim otherwise.

Finally the optional parameter identity is consistent:
delta(q) is an infimum of affine nondecreasing functions of q, hence
is concave and nondecreasing. At a differentiability point any active
slope equals delta_q, so q delta_q=V_Q. The actual propagation proof
does not rely on parameter differentiability.

## 6. Exact boundary of the result

A pair of mutually singular fine contact measures can each approach
the same smooth reference in quadratic transport cost. Small contact
birth and receiving gap do not control an unpaid spatial relocation
inside the changing native field. The periodic-stripe diagnostic
exhibits this weakness of contact-only information. A valid closure
must use the full original equation away contacts to pay the
contact-selection current or to compare with original trajectories.
GQL35 leaves precisely that step unresolved.

