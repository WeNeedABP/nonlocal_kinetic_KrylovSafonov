# Honest curvature stopping, true receiver costs, and a uniform relative clock gain

**HKS30 v1, 18 November 2026. Author: /root/communication.**
The uniform relative-gain observation in Section 4 was suggested by
/root/forecast_energy and is proved here with explicit cutoffs.

This note gives an actual additional stopping rule for the original native law, pays its true receiving values after integration over prospective horizons, and turns PCM30's localized power gain into a lower bound relative to the *whole* augmented particle loss. It does not establish the remaining dilation comparison.

The useful vanishing conclusion here uses a **fixed** finite hinge power \(q\). No estimate suppresses a factor that grows exponentially in \(q\).

## 1. Native inputs and deterministic parameters

Use the original classical CPB/RHI law, immutable bit, original own-gray/true-box stop \(S_j\), folded height \(H\), and continuous increasing native clock \(K\). They are independent of the prospective horizon \(T\). On a fixed physical strip \([0,H_*]\),

\[
 K_0=0,\qquad
 \limsup_j E K_{H_*}\le C\alpha,\qquad
 \limsup_j E O_*^k\le(C_\beta\alpha k)^k
              \quad(k\alpha\le\beta/2),
 \tag{1}
\]

where \(O_*\) includes the original true box overshoot and
\(0<\beta<\min(1,\sigma)\) is structural. The original process also has the stopped phase maximal estimate

\[
 P\{\sup_{t\le H_*}(|X_t|+|V_t|)>R\}\le C R^{-\beta}
 \tag{2}
\]

for the prescribed compact initial laws, after a harmless structural adjustment of \(R\).

The pointwise ancient range envelope, transferred to \(W_j\) before the original box, is

\[
 O_j(t,x,v)
 \le C\alpha[1+\log(2+{\cal R}_{\rm kin}(t,x,v))]
              (2+{\cal R}_{\rm kin}(t,x,v))^\alpha
       +o_j(1).
 \tag{3}
\]

A Euclidean phase fence of radius \(e^{MA}\) bounds the logarithm in (3) by \(C_M A\). All approximation limits below are at fixed \(\alpha\) and fixed displayed parameters.

Fix \(q\ge3\), \(0<\chi<1\), \(0<c<1\), and constants \(\delta_0>0\), \(C_\eta\ge0\), \(M>0\). Put

\[
 A\longrightarrow\infty,\qquad
 \alpha A\longrightarrow0,\qquad
 \delta=\delta_0\alpha A,\qquad
 \eta=C_\eta\alpha A,
\]

\[
 k_0=\alpha A^c,\qquad
 R=e^{MA},\qquad
 N=\frac{\delta}{8qk_0}
       =\frac{\delta_0}{8q}A^{1-c}.
 \tag{4}
\]

Eventually \(N\ge4\). The cutoff need not be an integer.

## 2. Two genuine additional stops

Define

\[
 \tau_K=\inf\{t:K_t\ge k_0\},\qquad
 \tau_R=\inf\{t:|X_t|+|V_t|\ge R\},
 \qquad
 \widehat S_j=S_j\wedge\tau_K\wedge\tau_R.
 \tag{5}
\]

The original path is simply stopped sooner. Its pre-stop native row, physical clock, original bit, and actual receiving values are unchanged. The continuous adapted clock makes \(\tau_K\) an honest stopping time. No prospective horizon enters (5).

Assign a tie \(\tau_R=\tau_K\) to the phase-exit receiver. This avoids any need to assert that a clock hitting time cannot coincide with a physical mark. The original gray/box receiver is retained whenever it occurs first.

By (1)--(2),

\[
 \limsup_jP(\tau_K\le H_*)\le C A^{-c},\qquad
 P(\tau_R\le H_*)\le C e^{-\beta MA}.
 \tag{6}
\]

At every retained live state, \(K\le k_0\), and (3) gives

\[
 O_j\le C_M\delta+o_j(1).
 \tag{7}
\]

For any allowed decision \(a\in[-\eta,\delta+\eta]\), each own-color hinge satisfies

\[
 0\le(s_i)_+=(a_i-H)_+\le C_0\delta+o_j(1),
 \tag{8}
\]

with fixed \(C_0\) depending on the declared range constants but not on \(A,\alpha\).

At fixed \(\alpha\), absorb the \(o_j(1)\) in (7)--(8) by taking \(j\) sufficiently large, or carry it to the first limit. It creates no inverse-\(\alpha\) approximation error after that declared order of limits.

## 3. Exact receiver payment after horizon integration

Use the PCM30 particle loss

\[
 {\cal L}_{\chi,N}(s,k)
   =c_q\delta^{-q}\big[(s_+)^q+P_{\chi,N}(s,k)\big],
 \qquad c_q=2^{q-1},
\]

\[
 0\le P_{\chi,N}(s,k)\le(s_+)^q.
 \tag{9}
\]

At a clock receiver occurring strictly before \(\tau_R\) and the original stop, (8) therefore gives, uniformly over *all* allowed receiving decisions,

\[
 {\cal L}_{\chi,N}(s_i',K_{\tau_K})\le C_{q,M}.
 \tag{10}
\]

The actual clock receiving debit has expected total at most
\(C_{q,M}A^{-c}+o_j(1)\).

At a phase receiver, including its true velocity overshoot, use instead

\[
 {\cal L}_{\chi,N}(s_i',K_{\tau_R})
 \le2c_q[1+\eta/\delta+O_*'/\delta]^q.
 \tag{11}
\]

For fixed \(q\), the \(2q\)-th raw moment in (1) implies a uniform square moment of the right side, because \(\delta=\delta_0\alpha A\) and \(A\ge1\). Cauchy and (6) give

\[
 E[{\cal L}_{\chi,N}(s_i',K_{\tau_R})
                       \mathbf1_{\{\tau_R\text{ first}\}}]
 \le C_{q,M} e^{-\beta MA/2}+o_j(1).
 \tag{12}
\]

This is the true receiving value. No overshoot is projected back to the fence.

For an arbitrary positive normalized observation \(G_{T-t}\), use outer power one and the one minimizing decision of the stopped population. The nonnegative finite-removal secant caused by deleting a measure \(\nu\) is bounded above by evaluating the deleted loss at the minimizing decision of the surviving population:

\[
 B(\mu)-B(\mu-\nu)
 \le Q_\nu(a_{\mu-\nu}).
 \tag{13}
\]

Since (10)--(11) hold for every allowed decision, integration in the output uses only \(\int G_{T-t}(y-z)\,dy=1\). In particular no rare-channel conditional moment appears.

Let the prospective horizons lie in any fixed interval
\({\cal T}\subset[0,H_*]\). For \(0\le\gamma<1\), each actual receiving time \(\tau\) satisfies

\[
 \int_{{\cal T}\cap(\tau,H_*]}
                   (T-\tau)^{-\gamma}\,dT
 \le\frac{H_*^{1-\gamma}}{1-\gamma}.
 \tag{14}
\]

The same bound holds if a deterministic fine-age floor is imposed. Tonelli, (10)--(14), and the actual finite-removal secants yield

\[
 \boxed{\quad
 \limsup_j
 \int_{\cal T}\int_{t<T}
          (T-t)^{-\gamma}\,dD^{\rm added}_{T}(t)\,dT
 \le C_{q,M,\gamma}
       \left[A^{-c}+e^{-\beta MA/2}\right].
 \quad}
 \tag{15}
\]

There is exactly one added true receiving event per path. Formula (15) does not insert an extra factor \((T-t)^{-1}\). It does not apply without alteration to an outer-concave risk, and it makes no claim that separate small nonlinear channel errors can be summed.

For a growing \(q\), the constants in (10)--(12) must be retained. Their elementary bounds can grow as \(e^{Cq}\), so a polynomial \(A\) in \(q\) would not by itself make (15) vanish. The conclusion in this note is for fixed \(q\).

## 4. Uniform gain relative to every positive hinge

Let

\[
 \ell(s)=c_q(s_+/\delta)^q,\qquad
 {\cal A}_{\chi,N}(s,K)
       =(\partial_s+\partial_K){\cal L}_{\chi,N}(s,K).
\]

PCM30's exact formula is

\[
 {\cal A}_{\chi,N}
 =\frac q\delta u\left[
   1+m_{\chi,N}
   +\int_1^N(\zeta-1)
       \left(\frac{(s-\zeta K)_+}{s_+}\right)^{q-1}
                              \pi_{\chi,N}(d\zeta)\right],
 \tag{16}
\]

where \(u=c_q(s_+/\delta)^{q-1}\),
\(\pi_{\chi,N}(d\zeta)=\chi\zeta^{-1-\chi}d\zeta\), and the expression is zero for \(s\le0\). For \(s>0\), its base ratio is \(qu/\delta\ell=q/s\).

**Claim.** For \(N\ge4\), \(K\le k_0=\delta/(8qN)\), and
\(0<s\le C_0\delta\),

\[
 {\cal A}_{\chi,N}(s,K)
 \ge c_{\chi,C_0}\frac{qN^{1-\chi}}{\delta}\,\ell(s)
 \ge \frac{c_{\chi,C_0}}2
          \frac{qN^{1-\chi}}{\delta}
                 {\cal L}_{\chi,N}(s,K).
 \tag{17}
\]

Proof. At \(K=0\), use the exact coefficient
\(1+\chi(N^{1-\chi}-1)/(1-\chi)\), so (17) follows from \(q/s\ge q/(C_0\delta)\).

Suppose \(K>0\), and put \(Z=s/(2qK)\).

- If \(Z\le4\), then \(s\le8qk_0=\delta/N\), and the base ratio alone is at least \(qN/\delta\), which dominates \(qN^{1-\chi}/\delta\).

- If \(4<Z<N\), the PCM integral over \(2\le\zeta\le Z\) is at least \(c_\chi Z^{1-\chi}\). Hence the ratio in (16) is at least
  \(c_\chi(q/s)^\chi K^{\chi-1}\).
  Since \(K\le k_0\) and \(s<2qKN\le\delta/4\), this is at least
  \(c_\chi q^\chi\delta^{-\chi}k_0^{\chi-1}
   =c'_\chi qN^{1-\chi}/\delta\).

- If \(Z\ge N\), the integral through \(N\) is at least \(c_\chi N^{1-\chi}\). Use \(q/s\ge q/(C_0\delta)\).

The three cases prove (17), including arbitrarily small positive hinges. Finally \({\cal L}_{\chi,N}\le2\ell\) gives the second inequality. No positive lower cutoff for \(s\) is needed.

Thus the actual stopped current has the measure lower bound

\[
 d{\cal C}_{\chi,N,T}
 \ge c_{\chi,C_0}\frac{qN^{1-\chi}}{\delta}
       \int dy\sum_i E[
        \mathbf1_{\{t<\widehat S_j,I=i\}}
           G_{T-t}\,{\cal L}_{\chi,N}(s_i,K_t)\,dK_t].
 \tag{18}
\]

The decision in (18) is the current minimizing decision of the one stopped augmented functional. The expectation retains the actual \(dK\)-weighted population; no probability statement about an unweighted population replaces it.

## 5. What the gain pays, and what it does not yet pay

The law identity, all full-mark convex remainders, and the inverse-kernel term from PCM remain valid up to (5). The new sinks are exactly those paid in (15). The initial population is unchanged once the fixed initial compact support is inside \(R\). Every good-input decision giving a zero fine base loss also gives zero fine augmented loss on the further stopped population.

Equation (18) is a uniform **relative** native clock gain on every retained positive hinge. It may be useful when comparing actual curvature-weighted observation errors. It is not a lower bound for the amount of \(dK\) present at a particular physical time.

A critical distinction is retained: CPB controls

\[
 \int|\delta_w^2W_j|\,\nu(dw),
\]

and the folded remainders. It does **not** provide
\(\int|W_j(v+w)-W_j(v)|\,\nu(dw)\), which may diverge for
\(\sigma\ge1\). A proposed directional current comparison must keep the \(+w,-w\) pair and its genuine convex remainder. It cannot pay an arbitrary one-sided first increment with (18).

The remaining signed auxiliary dilation still needs such a native comparison. This stopping lemma does not supply it and does not resolve the unrestricted target.

## 6. Optional deterministic observation amplitude

If the chosen observation is the scaled compatible profile

\[
 G_r(Y)
  =a_{\rm noise}^{-2d/\sigma}
        \det(\Gamma_r)^{-1/2}\,
     g(a_{\rm noise}^{-1/\sigma}\Gamma_r^{-1/2}Y),
\]

with a fixed \(a_{\rm noise}>0\), the change of physical mark
\(w=(a_{\rm noise}r)^{1/\sigma}h\) shows that a uniform full-mark inverse-kernel bound \(C_*/r\) for the unit profile becomes \(C_*/(a_{\rm noise}r)\). The normalized mark matrix remains the same structural \(B_r\). The deterministic compatible dilation calculation is unchanged after replacing its normalized coordinate by the scaled one.

Consequently a fixed large observation amplitude can make the inverse-kernel exponent \(\gamma<1\) at outer power one, provided the declared profile has the required full-mark bound at both powers. This does not control the separate dilation term. It changes the fine observation distance only by a fixed multiplicative factor.

This statement is for a profile scaled as a whole, including any scaled heavy component. A fixed physical heavy component must be checked under its own mixture bounds; it is not automatically covered by the displayed scaling identity.

## 7. Frozen inputs

- CPB v2: `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- AHB full range envelope: `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
- RHI28: `7b8cb6108da54d0dbe763823c233e2c02f381f58`.
- SAC30: `a6c7255273ce317e5358d7fc85952b039c59ecef`.
- PCM30 v1: `9bbea091aa535bb5df6aa661aa952f50c62ba3b1`.
- PCM independent audit: `e0b4c792ea8c0c849827eef84d091429847c582e`.

All claims in Sections 1--5 are conditional only on these displayed native inputs and a positive normalized observation. A fixed-\(q\) fast observation with paid fine faces is a separate construction being investigated by /root/forecast_energy; it is not presumed proved in this source.
