# Independent audit of the strict-future marginal clock identity

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE exact SFC34 source
`notes/mollification_strict_future_clock_marginal_rectangle.md`,
blob **b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**. Independently
reconstructed the finite-slab chronology F6--F7, the source and
concavity allocation F9--F13, and the joint KL F14. Also read the
COMPLETE inherited moving-future-clock source MFC,
**a9cfe9ae3aaf487ea462300e0c070b500ef91d03**, at this audit.

**Verdict: NO_GAP_FOUND in the stated finite-band, finite-classical,
bounded-cap and positive-observer-floor scope.** The note explicitly
retains the operational and floor-removal limiting obligations; this
audit does not upgrade them to a completed native rectangle estimate.

## 1. Independent-copy law and chronological generator

At each deterministic physical time, the exogenous residual Q clock
has future increments independent of the actual physical past. The
strictly-future-tagged current population therefore has exactly the
same ONE-TIME entropy average as the true past-averaged physical law
observed with an independent future-clock copy. SFC does not claim a
multitime equality of the coupled physical process and its original
clock. This distinction is essential and is retained throughout.

For a fixed terminal H=t+r, the forecast phase M_r Z_t has zero
between-jump transport derivative. The independent covariance is
the integral of Q D_(H-s)D_(H-s)^T over (t,H], plus a constant floor.
Its only along-H change is deleting its initial slab. The small
variation of D_(H-s) within a finite-rate slab contributes o(dt),
not an additional finite drift.

Condition on the observer after t+dt, calling its covariance C.
Then the outgoing quantity is E(mu_(t+dt),C). The incoming average
is E over the slab of E(mu_t,C+C_slab). Their difference is split by
adding and subtracting E(mu_t,C). The first difference is solely
the actual averaged physical generator at C. The second is solely
the independent observer deletion.

At finite band rate lambda=(1-c)nu_total, the latter incoming mean is

    (1-lambda dt)E(mu_t,C)
       +(1-c)dt int E(mu_t,C+B_Q)nu(dQ)+o(dt).

Subtracting E(mu_t,C) produces exactly
`(1-c)dt int [E(mu_t,C+B_Q)-E(mu_t,C)]nu(dQ)`. This checks F6,
including the no-event survival contribution. Its sign in the outgoing
minus incoming identity is negative. Combining with the true physical
tangent and material height derivative gives exactly F7.

In particular no finite conditional physical population jump occurs
when the INDEPENDENT observer copy has an atom. Adding such a jump to
the averaged physical generator would count the physical motion twice;
SFC explicitly avoids it. No stopping-time conditioning or Markov
selection is used in this argument.

## 2. Palm carrier and full original signed means

The true incoming history, current inserted Q and strictly remaining
future observer have precisely their causal original Palm law. The
row R_(t,j,Q) can depend on the complete actual incoming history; no
reduction to a state-only row is needed. The height fields and true
receivers in X_R and X_G are consequently the original ones.

The base variation DJ_C(u) is independent of the inserted Q as a
functional on the incoming parent. Averaging the two original branch
means with rates c and 1-c therefore recovers the full original
generator before estimating it. Adding the continuous forecast
height term gives the base test applied to F'(u)(T+L_original)u.
The native source clock is unchanged. Neither absolute generator
variation nor a cap-dependent source clock is inserted.

## 3. Outgoing concavity and entrance allocation are not duplicates

Euler homogeneity gives `sum T_i n_i=E`. Defining
`D_P=sum T_i n_i^+-E_P^+` therefore yields exactly

    X_P=E_P^+-E+D_P.

For the residual branch, subtraction of the copy heat gain replaces
E by E(C+B_Q), giving F10. Its first difference is precisely the
residual bridge's real endpoint difference. The extra D_R is a
separate outgoing test gap, absent in the fully clock-conditioned
finite-jump entropy experiment.

For the common branch, subtraction of the original signed height
mean gives `A_G+D_G`. This is algebraically the same complete tangent
action called N_G+R_G elsewhere. SFC never adds both representations.

The exact residual entrance is

    DJ_C(u)[m-u]+B_C(u,m)+[J_(C+B)(m)-J_C(m)]
                                      -[J_(C+B)(u)-J_C(u)].

Thus the strengthened positive entrance R_entr and frozen-pre heat
in F13 have the correct signs and frames. The operational bridge
starts with m and the mirrored observation, and ends at the actual
receiver with the base observation. If EBI/ICT modifies its interior,
its own changed densities/current/source are used, while its physical
endpoints remain fixed. No old operational term is silently reused.

## 4. Joint source KL and its scope

For the true post joint carrier, the post-optimal tested measure has
equal colour masses e_post(y)/2 at each receiving output. The ratio
of its density to the base-tested measure is T_i^+(y)/T_i^0(y).
Because both products of tests equal 1/4, the integrated logarithm
vanishes. The unequal total masses then give exactly

    KL(L_post||L_base-at-post)=D_P.

The bounded-tag square-root comparison therefore proves F15. Its
second term uses the old test evaluated at the RECEIVING output.
It is not the physical-pre tagged measure. SFC retains that distinction
and only proposes positive row domination after reaching this honest
linear receiver pairing. SET34 supplies a separate finite endpoint
transfer; neither source claims an arbitrary interior PMG transfer.

## 5. Limit checks at the declared finite stage

At fixed classical source compact and positive covariance floor, the
even Gaussian row comparison and local C2 bounds give O(Q) in L1 for
the signed small-Q observed population increment. The cap cone is
preserved along the segment between pre and post populations: each
colour lies between c_M and 1 times the corresponding common mixture
carrier. Thus the first variations are uniformly bounded on that
segment, and the finite entropy increment is also O(Q). This explicitly
justifies an O(Q) bound for the nonnegative outgoing D_P at this stage.
The original signed height means and the observer heat have their
matching O(Q) bounds. The large-Q rate is finite. Consequently the
finite-band algebra has the stated ordinary compensated limit whenever
the remaining operational terms satisfy their separately declared
localization bounds.

These estimates do not remove the observer floor or prove the native
history payment. The future observer remains unstopped; true exits
retain their complete crossing mark and actual endpoint. Forgetting
past Q labels can increase the coarse entropy by common coarsening,
but cannot supply a fine upper bound. SFC correctly requires the
native global height barrier for that fine face. All of these scope
conditions agree with the inherited MFC warning: deleting labels does
not by itself manufacture an unpriced coercive term.
