# Audit of the global concave-quadratic source constraint

Date: 20 November 2026. Auditor: `/root/duality_bridge`.

Candidate: `notes/challenge_global_concave_quadratic_constraint.md`, exact Git blob **dc03f0ca0be5f60c808cc06b55b2878527075c36** (**GQC34**).

Verdict: **NO_GAP_FOUND in the stated aggregate-source scope.** This is a written mathematical audit, not formal verification. The unrestricted target is not resolved.

## Sources and scope checked

The candidate was read completely. Its actual-law source conventions were checked against the fully read GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, TGS34 **535263eb8f4bc47371140456200d4b1c759c6dad**, and ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**. The earlier independent TGS audit is **02d1d1bffc0bec334d382d1f3cf2c85d24d32d72**. All source expectations use the declared common live measure; stopped-value expectations include the actual exit receiver.

The new constraint is an aggregate inequality on the original native field W. It is not a conditional drift inequality and does not make W a martingale. The finite-stage construction retains its finite-stage coefficient bounds; no uniform bound on either dual multiplier is assumed.

## 1. Quadratic and stopped identities

For every real w, writing O=(-w)_+ +(w-1)_+ gives exactly

    [w(1-w)]_-=O+O^2.

For w in [0,1] both sides vanish. For w=-O or w=1+O the left side is O+O^2. Consequently the inherited upper-row overshoot moment bounds give the stated O(alpha) negative-part occupation without an assertion that W lies in [0,1] globally.

For P=W(1-W), the full original jump generator obeys

    (T+L_q)P=(1-2W)(L_uW+f_rem)-Gamma_q W,

with Gamma_q W=int q|delta W|^2 nu. The factor in front of Gamma is one: the second derivative of P is -2 and the generator is normalized by one half on centered second differences.

Let F(t)=E P(t wedge tau,Z_(t wedge tau)). Stopped Dynkin has

    dF=E_live[(1-2W)(L_uW+f_rem)-Gamma_q W]dt.

Multiplying by chi(t)=T_*-t and integrating gives

    int chi E_live Gamma_q W + int_0^T_* F(t)dt
      = int chi E_live(1-2W)L_uW
        +T_*F(0)+int chi E_live(1-2W)f_rem.

This reproduces C8, including the positive sign of the stopped occupation on the left. The vanishing final value of chi removes only the final weighted face, not the integrated stopped occupation. The full crossing jump remains in Gamma and in the stopped value.

Splitting F into its positive and negative parts and using C_M<=d_C gives C9 with both nonnegative terms retained. Restricting to an earlier horizon with chi>=c_*>0 gives C10. The bound requires this actual horizon gap.

## 2. Comparison with the former two constraints

With the actual live posterior r and the conventions of TGS,

    (1-2W)=(1-2r)-2(W-r),
    C_M=A_H-2A_2.

Thus A_H<=0 and A_2>=0 imply A_H<=0 and C_M<=0. The converse does not follow: the latter permits a negative A_2 whenever it is at least A_H/2. The new feasible class is therefore larger, while the direct P-chain still proves the same full weighted square-work upper bound.

The second coefficient b_C=chi(1-2W)delta^2W contains no source posterior. It is nevertheless integrated against the same actual live carrier as b_H. Replacing it by an independently chosen measure, or inserting an additional arbitrary test, is not justified.

## 3. Finite-dimensional source realization

At fixed candidate flow, both constraints are linear in the controlled row. The penalty C11 has the same two-number orthant form as TGS. The source coefficient b_C is a deterministic finite-stage field, so it introduces no new posterior discontinuity. Its contribution to the strong-monotonicity argument is the usual positive quadratic form obtained by differentiating the clipped affine row. GST's positive compact-map realization can therefore be applied with these two declared constraints.

This imports the already stated finite-stage realization theorem, not an assertion that the unconstrained old law automatically has the new resource. The cap/birth constraint discussed in the last paragraph of the candidate defines another optimization problem if it is added.

## 4. What the extra constraint does and does not cancel

There is an exact useful reformulation. For every centered increment,

    (1-2W)delta_w^2 W
       =delta_w^2[W(1-W)]
          +|W(v+w)-W(v)|^2+|W(v-w)-W(v)|^2.

Hence b_C is a native concave-polynomial curvature plus a positive square increment. On a law satisfying C9 the original-row integral of the latter is O(alpha+d_C), on an earlier resource horizon. The polynomial itself has O(alpha+d_C) positive occupation and O(alpha) negative occupation.

This identity is not yet a signed cancellation for the entropy-current dual. Its multiplier tau_C may diverge. Neither C9 nor the small occupation of P bounds tau_C times the square increment, and no receiving-current estimate on a different carrier follows from the occupation alone. The remaining parallel mode can therefore not be discarded by treating this source as an unweighted O(alpha) error.

If A_H is also imposed, the TGS square identity and the two resource estimates show that A_2 is O(alpha+d_H+d_C), in the same fixed-stage/ordered-limit scope. This is an aggregate numerical consequence; it gives no sign for A_2 and no control of an unbounded multiplier times A_2. The exact change in feasible set is the improvement that is established here.

## Conclusion

GQC34 correctly restores full original square work and intermediate-value occupation using a weaker, posterior-independent second source constraint. It preserves the true exit values, full receiving tails, and actual common carrier. A quantitative passage from a small dual residual to kinetic communication remains an additional obligation.
