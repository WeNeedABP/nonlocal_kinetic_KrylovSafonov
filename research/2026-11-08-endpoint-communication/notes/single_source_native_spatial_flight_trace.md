# A single genuine birth isolates a purely spatial native flight trace

Date: 2026-11-09 UTC. Author: `/root/scalar_endpoint`.
Abbreviation: SFT.
Status: **paid auxiliary reduction; independent audit requested.**
The remaining signed spatial forecast trace is not bounded.

Inputs are TSF, `two_source_flight_native_temporal_trace.md`,
blob `df02722e5b0d204c4f8293b20a1d6e918068852d`,
and RTC, `raw_tsc_cohort_decoder_and_copy_current_gate.md`,
blob `63823e2abd360d50e506a018ab3124928fd72626`.
The actual source, full original TSC future, raw native field, and
conditional future budgets are exactly those in TSF1--6. RTC's
common receiving mean and square-root optimization are inherited.
The new reduction puts that SAME mean on the source-conditioned
age strip and removes all terminal velocity coordinates from the
free-versus-actual trace.

## 1. The actual once-born population and its paid receiver average

Fix H>0. Mark TSF's constant-rate genuine p_H source, with immutable
I, and use its compensator-normalized first POSThistory at time
\(s\in(0,1)\). Write \(V_s^+=V_{s-}+W_1\), and follow its ACTUAL
future to \(t=s+u\), \(1<u<2\). The first source does not freeze,
delete, or replace any later physical jump.

All expectations \(\mathbb E_s^+\) below use this Palm history and
its genuine descendant. The first PREhistory has exactly the
ordinary law at time s because the source rate is constant.
Its two tag masses are the original positive masses. TSF4--6 give

\[
 \int_0^1 \mathbb E_s^+\!\left[
     \int_s^3 C_U(r,Z_r)\,dr+
     \sup_{s\leq r\leq3}\mathbb E_s[\operatorname{clip}(Y_r)]
                    \right]ds\leq C_H\alpha,             \tag{SFT1}
\]

where the conditional range envelope is included as in TSF.
The harmless fixed-horizon notation \(D_\alpha(3)=O(\alpha)\)
is used here.

Let \(J(w)=c(1+|w|)^{-d-\sigma}\) be an even probability density.
It satisfies \(J\leq C\nu\) and has every strict sub-sigma moment.
The actual receiving identity, negative-range debit, and then the
TIME-INTEGRATED curvature estimate in SFT1 give

\[
 \int_0^1\!\int_1^2
  \mathbb E_s^+\!\int J(w)
       |F_\alpha(s+u,X_{s+u},V_{s+u}+w)-I|\,dw\,du\,ds
                                      \leq C_H\alpha.     \tag{SFT2}
\]

This is the same calculation as TSF7--9 with J as the terminal
receiving kernel. A sufficiently small constant multiple of J is
itself a genuine finite source channel below the original lower
row, if one wants the literal second-event representation.
No future event is placed inside a predictable compensator.
The estimate is averaged in u; it is not an instantaneous
receiving-curvature assertion.

There is also a uniform actual critical velocity tail on this
once-born strip:

\[
 \int_0^1\!\int_1^2
       \mathbb P_s^+(|V_{s+u}|>R)\,du\,ds
                                 \leq C_H R^{-\sigma},
                           \qquad R\geq R_H.             \tag{SFT3}
\]

Indeed the PREvelocity has the ordinary weak-critical tail, W_1
has the Student tail, and the postbirth actual velocity increment
has the conditional upper-stable maximal bound over at most two
time units. A union bound proves SFT3. It does not use a moment
of a source-count weight or a comparison with an additive future.

## 2. One common spatial mean is faithful on this exact strip

Define, exactly as in RTC,

\[
 m_{\alpha,R}(t,x)=\frac1{|B_R|}
                        \int_{B_R}F_\alpha(t,x,c)\,dc,
                      \qquad 0\leq m_{\alpha,R}\leq1.     \tag{SFT4}
\]

For \(|v|\leq R\), the lower bound for J on \(c-v\), \(c\in B_R\),
and binary linear averaging imply

\[
 |m_{\alpha,R}(t,x)-I|
 \leq C R^\sigma\int J(w)|F_\alpha(t,x,v+w)-I|\,dw.        \tag{SFT5}
\]

Combine SFT2--3 and choose \(R^\sigma=\alpha^{-1/2}\):

\[
 \int_0^1\!\int_1^2
   \mathbb E_s^+|m_{\alpha,R}(s+u,X_{s+u})-I|\,du\,ds
 \leq C_H(\alpha R^\sigma+R^{-\sigma})
                                      \leq C_H\sqrt\alpha. \tag{SFT6}
\]

The field in SFT4 is independent of the source history, the tag, and
the actual observed velocity. This is the RTC receiver estimate on
the once-born actual future, not a new zero-copy rate and not an
assumption that two copied posteriors agree.

## 3. The one-source FREE positions already overlap

Use only for comparison

\[
                    X_{s,u}^{\rm free}=X_s+u(V_{s-}+W_1).
                                                               \tag{SFT7}
\]

Conditional on the first PREstate \((x_0,v_0)\), its spatial density
is

\[
              u^{-d}p_H((x-x_0)/u-v_0).                 \tag{SFT8}
\]

The actual PREstate moment and fixed positive tag masses provide
one compact set with positive mass for each tag, uniformly in s.
Strict positivity and continuity of p_H give a positive lower bound
on that compact times \(u\in[1,2]\) and a fixed spatial output ball.
Thus the two free tagged SPATIAL densities have overlap at least
\(c_H>0\). In particular every common \([0,1]\)-valued spatial
decoder, including the actual time-dependent SFT4, satisfies

\[
 \int_0^1\!\int_1^2
     \mathbb E_s^+|m_{\alpha,R}(s+u,X_{s,u}^{\rm free})-I|
                                      \,du\,ds\geq c_H.   \tag{SFT9}
\]

The physical actual endpoint is not identified with this density.
A second independent terminal velocity mark is unnecessary for
this SPATIAL overlap assertion; TSF needed it for full phase overlap.

The constant can, if useful, be chosen uniformly for all sufficiently
large fixed H by scaling the output ball with H. On a fixed positive
input compact, the rescaled shifts \(x_0/H,v_0/H\) remain bounded,
and p_1 has a uniform positive lower bound on a fixed output ball.
Only the native receiver constants in SFT1--6 then depend on H.

## 4. The remaining debit is entirely spatial

Define the exact same-history signed trace

\[
 \mathcal R^{\,X}_{H,\alpha}=
 \int_0^1\!\int_1^2\mathbb E_s^+
 (1-2I)\{m_{\alpha,R}(s+u,X_{s,u}^{\rm free})
                    -m_{\alpha,R}(s+u,X_{s+u})\}\,du\,ds.
                                                               \tag{SFT10}
\]

Since \(|m-I|=I+(1-2I)m\) for a binary tag and \(m\in[0,1]\),
SFT6 and SFT9 give without any raw clipping remainder

\[
                  \mathcal R^{\,X}_{H,\alpha}
                                \geq c_H-C_H\sqrt\alpha. \tag{SFT11}
\]

Thus a signed upper bound strictly below \(c_H\), on THIS same
population and THIS common mean, would close the communication
argument. SFT11 has used the actual full absolute curvature budget
and its conditional temporal version to pay the complete actual
receiver side. It has not bounded the free spatial trace.

For comparison with a generator calculation, fix a smooth bounded
terminal spatial test \(\varphi(t,x)\) with bounded first two
spatial derivatives. For the actual first-source future set

\[
                    Y_r^t=X_r+(t-r)V_r,\qquad s\leq r\leq t.
\]

Then \(dY_r^t=(t-r)dV_r\) exactly. The full even-row jump formula
gives

\[
 \begin{split}
 &\mathbb E_s^+(1-2I)
       [\varphi(t,X_s+(t-s)V_s^+)-\varphi(t,X_t)]\\
 &\quad=-\frac12\mathbb E_s^+\int_s^t\!\int
    (1-2I)\,\delta^2_{(t-r)w}\varphi(t,Y_{r-}^t)
                                      k_r(w)\nu(dw)\,dr . \tag{SFT12}
 \end{split}
\]

All signs, the focal factor \(t-r\), and the FULL tail are retained.
The smooth test makes this integral absolutely integrable; evenness
cancels the finite-annulus first moment. No physical velocity moment
above the stable order is needed.

One may approximate the bounded continuous mean SFT4 by smooth
bounded spatial tests, first on compact sets. The two endpoint
expectations converge, using boundedness and the actual tail
bounds. Therefore SFT12 gives a signed limiting interpretation of
SFT10. This does not assert uniform absolute integrability of the
forecast curvature of those approximations. The native budget
controls vertical differences of the LIVE U at time r, whereas
SFT12 contains spatial differences of the terminal mean at the
forecast point \(Y_r^t\). An exchange of those traces remains unpaid.

## 5. Scope of the gain

The reduction removes the terminal velocity discrepancy and the
full-phase two-mark Jacobian from the final obligation. The actual
receiving mean is paid at the inherited square-root rate on the
correct source-conditioned age strip. The remaining signed test
is purely spatial and uses one actual source.

It does not control that spatial trace by a displacement metric,
assume a conditional common semigroup, invoke a shifted Ito formula
for U, or turn a weak endpoint comparison into total variation.
In particular \(\delta_w^2m_{\alpha,R}\) in the physical velocity
coordinate is identically zero; that fact supplies no bound on the
spatial forecast difference in SFT12. The missing ingredient is a
temporal/transport relation for this SAME common receiving mean,
and the unrestricted target remains unresolved.

