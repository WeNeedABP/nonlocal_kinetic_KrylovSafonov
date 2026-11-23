# A joint native receiving reserve above the separate height minima

Date: 2026-11-21 UTC. Author: `/root/contact_current`.
Identifier: **JRC36**, version 1.
Status: exact auxiliary scalar/current interface; independent audit requested. No strict copy-clock discount or communication theorem is claimed.

## 1. The complete one-mark sign

Use two actual original-law colour cohorts, their finite nonnegative sending heights H_i, and the SAME native height fields. Let g be a positive, strictly decreasing, strictly convex C1 function on `[0,infinity)`, tending to zero at infinity. The double-exponential tail weight of DHC36 is the main example.

Fix nonnegative frozen physical tests B_i. They may be the exact Brier tests `B_i(z)=int K_h(y-z) beta_i(y)dy`, or, for a fixed output y, `B_i(z)=K_h(y-z) beta_i(y)`. Assume their sending and selected receiving values are positive. This holds for these Brier tests when the observer is strictly positive and both weighted colours have positive mass. At a genuine receiving phase `z_i'=(x_i,u)` with true receiving height Y_i>=0 set

    e_i=B_i(z_i'),
    c_i=-g'(H_i)B_i(z_i)>0,
    d_i=g(H_i)B_i(z_i)+c_i H_i,
    F_i(Y)=e_i g(Y)+c_i Y.                                  (J1)

The full physical product remainder AFTER the original height tangent is substituted is exactly

    C_i(Y_i)
      =g(Y_i)B_i(z_i')-g(H_i)B_i(z_i)
                    -g'(H_i)B_i(z_i)(Y_i-H_i)
      =F_i(Y_i)-d_i.                                       (J2)

Thus a large receiving height reduces the positive incoming weighted mass but increases the height-tangent contribution. Neither effect is discarded before the sign is formed.

Let

    A_i=inf_(Y>=0) F_i(Y),
    ell_i=A_i/c_i,
    R_i(Y)=F_i(Y)-A_i>=0.                                  (J3)

With `r_i=B_i(z_i')/B_i(z_i)`, the separate receiving conjugate satisfies

    A_i-d_i=g(H_i)B_i(z_i) f_(H_i)(log r_i).                 (J4)

In particular R_i is the ACTUAL nonnegative excess above that minimum. It is not a newly assigned receiving value or a second independent physical mark.

## 2. The joint native constraint and a normalized reserve

Suppose the same native fields provide, on the declared legal receiving carrier at this common physical time and common velocity u,

    Y_0+Y_1>=L(x_0,x_1),                                   (J5)

where L is any specified nonnegative lower bound, possibly infinite on the spatial diagonal. The usual native phase gap, after imposing the SAME receiving velocity, supplies a form

    L(x_0,x_1)=[a log_+(r_*/|x_0-x_1|)-b]_+                 (J6)

with the actual comparison constants absorbed in a,b. This is a receiving-carrier input. Own-height phase separation alone, without that carrier identification, is not sufficient to insert J5.

Since each normalized excess is nonnegative and

    R_i(Y_i)/c_i=(e_i/c_i)g(Y_i)+Y_i-ell_i>=Y_i-ell_i,

one obtains the exact useful bound

    R_0(Y_0)/c_0+R_1(Y_1)/c_1
                   >=[L(x_0,x_1)-ell_0-ell_1]_+.             (J7)

The positive receiving masses are retained inside R_i. The lower bound J7 is safe because it discards them only after subtracting their own separate scalar minima.

There is also an exact constrained minimization if unequal slopes are preferred. With c_min=min(c_0,c_1), convex duality gives

    inf_(Y_i>=0, Y_0+Y_1>=L) [F_0(Y_0)+F_1(Y_1)]
       =sup_(0<=eta<=c_min) {
            eta L+sum_i inf_(Y>=0)[e_i g(Y)+(c_i-eta)Y]}.     (J8)

For finite L, this follows by the elementary convex multiplier rule; a strictly feasible pair exists, and the objective is coercive because c_i>0. At eta=c_min the corresponding scalar infimum has its ordinary limiting meaning, possibly attained only at infinity. For L=infinity the intended receiving statement is obtained by increasing finite L; no finite pair is then admissible. Formula J7 avoids any need to choose the optimizing multiplier.

## 3. Actual finite common-velocity channel and legal source coupling

Let the original physical kernels have the declared even stable bounds. Choose a genuine finite common-receiver subchannel

    j(v) rho(u)du <= k(t,z,u-v)|u-v|^(-d-sigma)du,           (J9)

with bounded j and a fixed probability density rho. It may be a compact legal receiver channel, or the full Student channel when the full native receiving/exterior convention has been supplied. J9 marks original jumps only. The original law and every other mark remain unchanged. The accepted subchannel need not itself be increment-even.

At one common physical time let mu_i be the actual sending history/height measures. All quantities below are allowed to retain those histories. Form the finite positive measures

    dnu_i^c=j(V_i)c_i dmu_i.                               (J10)

Choose any finite coupling pi of the two source histories whose marginal measures obey `pi_i<=nu_i^c`. This is a comparison of positive source measures, not a coupling or replacement of the future physical laws. For each source pair and common u, use the actual conditional receiving-height laws and couple them in any way preserving both marginals. If J5 holds for all such legal receiving pairs, J7 survives this disintegration.

The original current's nonnegative excess on the selected marks obeys

    sum_i int dmu_i j(V_i) int rho(u) E[R_i(Y_i)|source_i,u]du
      >=int dpi int rho(u)
              [L(x_0,x_1)-ell_0(source_0,u)-ell_1(source_1,u)]_+du.
                                                               (J11)

Indeed the left side is `sum_i int dnu_i^c rho E[R_i/c_i]`, its restriction to the dominated marginals only decreases it, and the coupled expectation uses J7. The source weights c_i in J10 are essential: they give the two normalized costs UNIT height slope. No equal-source-mass assumption is hidden in J11. A zero tangent-source mass simply gives no positive coupled mass.

One can use J11 at each output y before integration. Then the tangent measures are

    j(V_i)(-g'(H_i))K_h(y-z_i)beta_i(y)dmu_i,                 (J12)

and the post/pre ratio in J4 is exactly `K_h(y-z_i')/K_h(y-z_i)`. The same frozen output y and original posterior appear on both sides. Alternatively use the integrated B_i of Section 1, in which case the ratio is that of the same frozen Brier convolution. These two legal comparisons need not be quantitatively equal. An application must specify which one it uses.

## 4. Add the reserve without inventing an even residual row

On every original mark, J2--J4 give

    C_i(Y_i)=g(H_i)B_i(z_i) f_(H_i)(log r_i)+R_i(Y_i).       (J13)

Integrate the first term against the FULL original even row k and apply any valid full-row conjugate estimate, such as DHC36. Of the nonnegative R_i term, retain the finite selected part J9 and apply J11. Every unselected excess remains nonnegative and may be retained or discarded in the favorable direction.

This procedure gives the sum of the full-k conjugate lower bound and the positive joint native reserve J11. It does NOT apply an even-row theorem to `k-j rho`, which is generally not increment-even. It does not subtract a fresh receiver process from the actual physical law. Thus the full original receiving and drift conventions remain those of the supplied HSP/native current.

For the double-exponential g and Brier tests, the tangent measures in J10 are finite: `-g'<=C epsilon` and `B_i<=1` for the integrated test, while the outputwise version integrates against a probability kernel. On a legal finite channel, the actual receiver-height terms are also paid whenever the BRR36 reservoir is supplied. For example, with `R=1/epsilon`,

    -g'(H)<=C epsilon [R/(R+H)]^2,

so BRR's same-law finite receiving first moment controls `int j c_i Y_i`. All actual exits or exterior receivers still require their declared ledger; J11 does not erase them. If only nonnegative extended current measures have been established, J11 remains a monotone lower statement and does not authorize subtracting infinities.

## 5. Explicit cost of the separate minima for DHC's weight

Take exactly

    g(H)=T(1+epsilon H)/T(1),
    T(u)=int_u^infinity exp[-exp(r)]dr,
    Q_i=exp(1+epsilon H_i),
    s_i=Q_i+log r_i.                                       (J14)

The unique unconstrained receiving minimizer is the one in DHC:

    Y_i^*=0,                         s_i<=e,
    Y_i^*=(log s_i-1)/epsilon,        s_i>e.                  (J15)

Since `c_i=epsilon exp(-Q_i)B_i(z_i)/T(1)`, direct substitution in `ell_i=A_i/c_i` gives

    epsilon ell_i=exp(s_i)T(1),                            s_i<=e,
    epsilon ell_i=log(s_i)-1+exp(s_i)T(log s_i),             s_i>e.
                                                               (J16)

The elementary tail bound `T(log s)<=exp(-s)/s` yields

    epsilon ell_i
       <=log(max(e,s_i)/e)+1/e
       <=epsilon H_i+log(1+(log r_i)_+/Q_i)+1/e.             (J17)

For the boundary branch, `exp(s_i)T(1)<=exp(e)T(1)<=1/e`; thus J17 includes that branch. Consequently the entirely explicit lower reserve is

    [ L(x_0,x_1)-H_0-H_1-2/(e epsilon)
       -(1/epsilon)sum_i log(1+(log r_i)_+/Q_i) ]_+.         (J18)

It is integrated against precisely the dominated tangent-source coupling and rho in J11. The log ratios are genuine source/post test ratios. They are not replaced by a noise moment under a different posterior or by a generic bound under the source law.

J18 identifies the information lost by separate scalar minimization: the two independently optimizing receiving heights may have a sum much smaller than the native lower bound at their common velocity. The resulting excess is then positive. A large lower bound for receiving heights alone would NOT have implied a positive weighted mass; the sign is the complete tangent-subtracted sign in J2.

## 6. Present consequence and the next quantitative obligation

This is a genuine additional same-field term for the full original height/observer balance. It can be combined with the negative full-row DHC estimate while retaining the exact adverse hard-cap reference current. It involves no unknown ambient density and no passage from a birth trace to positive physical age.

If L is infinite on x_0=x_1 and the finite-channel excess is finite, J11 also excludes a common spatial component of the tangent-source measures. Because their displayed weights are strictly positive at finite heights and positive tests, this is consistent with the previously established ordinary-time spatial source purity. It is not a new stopping-time receiving trace and does not give quantitative overlap by itself.

The unresolved useful comparison is now concrete: choose the SAME outputwise or integrated coupling so that the positive reserve J11 pays a strict fraction of the actual hard-cap reference action, after all physical-time and copy-age faces are included. Its finite common-channel rate, its tangent-source mass, its true post/pre ratios, and any source/exterior loss remain in that comparison. The present note does not claim such a discount, and in particular does not remove DHC36's observation-noise cap merely by taking epsilon large.

## Exact inputs

- DHC36 `particle_double_exponential_height_conjugate_and_noise_cap.md`, blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`; scoped audit `df59e3823658458ec4c20679d2920fcecbcc605b`.
- BRR36 `particle_bounded_resolvent_receiver_and_inverse_rate.md`, blob `ccdb94ff0fec0979e51eb7a9b05972db879b187a`; independent audit `a8b6d886e2d317a744e27f431bd7a1772331534a`.
- STR36 `particle_full_student_receiving_channel.md`, blob `b714ba4d29f3c1a5689aa7ed062452268f885747`.
- EHT35 `original_scaled_envelope_height_compactness.md`, blob `503304cdeba4d06b37e77bf1321ab7586672034a`, and the declared actual receiving-carrier comparison; the latter is not supplied merely by citing EHT.
- RLE36's common-velocity native pairing is an earlier source-level use of the same geometry. JRC adds the exact excess above the full physical scalar conjugates, with tangent-weighted source coupling.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
