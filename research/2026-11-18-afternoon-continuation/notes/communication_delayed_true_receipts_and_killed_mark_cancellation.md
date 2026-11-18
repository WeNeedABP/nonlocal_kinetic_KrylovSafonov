# DRE30 — Delayed true-record geometry and complete killed-mark cancellation

**Version 2, 18 November 2026.** Two auxiliary statements are proved: a cross-time one-color exclusion for short-lived records whose ACTUAL receiving heights are low, and a pointwise cancellation between a full powered-hinge native mark and its true removal. Neither statement pays all gate deaths or supplies a complete weighted native proof.

## 1. Original sources and conventions

Use the same sharp field, immutable bit, original kinetic law, and actual height as FRP30 v2 (`90858e05e71aabf11913b07883b1a628c2ec0b0d`), MHA30 (`620e683e610a89420df4ab919f4f9122a00ad652`), and SHC30 v2 (`75fa9954a5ce3248f3eaa81a12f70294a5380b57`). The full ancient spacetime modulus is the STE input recorded in AHB (`1f03dfed40ed048469ae409ca9921d6bc36be82c`), not merely a same-time modulus.

On the fixed compact region used below, write that modulus as
\[
 |U_\alpha(s,x,v)-U_\alpha(s',x',v')|
 \le (1+C_0\alpha)\,d_{\rm kin}((s,x,v),(s',x',v'))^\alpha ,
 \tag{1}
\]
where a fixed equivalent symmetric kinetic gauge is allowed. The concrete bounds below control the time, velocity, and characteristic-corrected spatial coordinates in this gauge. The classical approximations carry an additional error tending to zero first at fixed \(\alpha\); every strict inequality below survives that order of limits.

There are TWO distinct height variables. For source geometry, the raw OWN height is
\(Y_i=U_\alpha\) if \(i=0\), and \(Y_i=1-U_\alpha\) if \(i=1\).
For the actual CPB semimartingale and every true native receiving value, the height is the FOLDED height
\(H=\min(W_j,1-W_j)\), followed by the stated classical limit. Before the original own-color/gray stop, \(Y_i=H\). At an opposite-color killing receiver they need not agree: one can have \(Y_i'\approx1\) and \(H'\approx0\). No own-height substitution is made in a native stopped tangent below.

Fix \(\kappa\to0\) with \(\kappa/\alpha\to\infty\).

## 2. Cross-time one-color exclusion for delayed low records

Fix an observation time \(t\), a terminal horizon \(T>t\), and \(r=T-t\).
Each record is an ACTUAL source receipt
\[
 (s,X_s,V_s,I,Y_I(s,X_s,V_s)),\qquad t-\ell\le s\le t,
 \tag{2}
\]
whose source own height obeys \(Y_I(s,X_s,V_s)\le2\kappa\).
A live record is included by taking \(s=t\).
A retained stopped record is carried only by deterministic free flight after its source time. Its terminal forecast mean is exactly
\[
 \bigl(X_s+(T-s)V_s,\;V_s\bigr).
 \tag{3}
\]
In particular, this mean is independent of the observation time while the terminal horizon is held fixed.

Suppose two such records give the same observed output, with each normalized observation-noise vector bounded by \(R\ge1\). Thus their velocity errors are bounded by \(Rr^{1/\sigma}\), and their spatial forecast errors by \(Rr^{1+1/\sigma}\). The source velocities then satisfy
\[
 |V_{s_0}-V_{s_1}|\le2Rr^{1/\sigma}.
 \tag{4}
\]
For a one-sided characteristic correction,
\[
 \begin{split}
 &X_{s_0}-X_{s_1}-(s_0-s_1)V_{s_1}\\
 &\quad =
 [X_{s_0}+(T-s_0)V_{s_0}
   -X_{s_1}-(T-s_1)V_{s_1}]
 -(T-s_0)(V_{s_0}-V_{s_1}).
 \end{split}
\]
Consequently,
\[
 |X_{s_0}-X_{s_1}-(s_0-s_1)V_{s_1}|
 \le C R[r^{1+1/\sigma}+\ell r^{1/\sigma}].
 \tag{5}
\]
The analogous reverse correction has the same bound. If
\[
 Rr^{1/\sigma}\le\ell^{1/\sigma},
 \tag{6}
\]
the time, velocity, and spatial terms in the kinetic gauge all yield
\[
 d_{\rm kin}((s_0,X_{s_0},V_{s_0}),
             (s_1,X_{s_1},V_{s_1}))
 \le C_1\ell^{1/\sigma}.
 \tag{7}
\]
For example, the mixed spatial term in (5) is at most
\(C\ell^{1+1/\sigma}\), using (6).

Now take
\[
 \ell=\exp(-K\kappa/\alpha)
 \tag{8}
\]
with a fixed \(K\) sufficiently large compared with \(\sigma\).
If the two colors were opposite, their ACTUAL source field values would differ by at least \(1-4\kappa\). But (1) and (7) give the upper bound
\[
 (1+C_0\alpha)C_1^\alpha e^{-K\kappa/\sigma}
 <1-4\kappa
 \tag{9}
\]
for all sufficiently small \(\alpha\). Here \(\kappa/\alpha\to\infty\) absorbs the fixed gauge constants, and \(K/\sigma>4\) is enlarged to make the inequality strict.

Therefore the good-noise output population of these records is pure in the ORIGINAL color. Every nonnegative binary concave risk which is zero on a pure color, including raw \(R_p\) and all six PSC30 source-chain risks, is zero on this good subpopulation.

This is a cross-time overlap exclusion. It does NOT say that \(U_\alpha\) stays within \(2\kappa\) of its old value along a retained free flight. Obtaining that much stronger self-height statement would require a far smaller time scale.

There is also an indispensable receiving exception: a true killing mark may have \(Y_I(s,X_s,V_s)>2\kappa\), despite its pre-mark live height being small. This includes an opposite-color receipt even when its FOLDED receiving height is small. Such a record does not satisfy (2), and the theorem does not remove it or assign it a low height. FRP's full receiving-mass estimates remain separate from this geometric lemma.

## 3. A delayed removal is still a removal

Let \(P\) be the live prior, and let a true death of mass \(D\) at time \(s\) remove \(D\) from \(P\). If an auxiliary population \(E\) retains exactly \(D\) until \(s+\ell\), the enlarged total \(P+E\) has no removal at \(s\), and has the full removal of \(D\) at \(s+\ell\).

For a concave risk, population atoms are exact secants along the corresponding prior interpolation. The algebraic facts remain the same: the positive birth of \(E\) cancels the original negative death of \(P\) in the total at \(s\); it is not an extra positive source available to pay the later removal. A bound on the DIFFERENCE of the auxiliary \(E\)-birth and \(E\)-death cannot be substituted for a bound on the total delayed death without an additional exact current identity.

At a fixed horizon the record mean (3) is unchanged between birth and removal, and the observation ages differ by \(\ell\). This may make its kernel variation small when \(r\gg\ell\). Its held risk coefficient, however, also depends on the evolving surrounding prior. Neither kernel continuity alone nor the formal limit \(\ell\to0\) eliminates the live gate debit.

## 4. Exact cancellation at an actual killed mark

Let
\[
 \tau(H)=\frac{(g-H)_+^m}{g^m},\qquad m\ge2,
 \quad H<g,\quad a=g-H>0,
 \tag{10}
\]
and let \(G,G'\) be the true observation-kernel values at the actual sending and receiving phases of one original mark. Here and throughout Sections 4--5, \(H,H'\) are the NATIVE FOLDED heights, and \(\Delta H=H'-H\) is the actual stopped semimartingale increment. They are not replaced by the raw own heights \(Y_i,Y_i'\).
Let \(b(y)\ge0\) be ANY held nonnegative entropy first variation at the current output. It is not differentiated through its optimizer.

The actual native semimartingale is
\[
 dH=dM-dK+e_jdt,\qquad dK\ge0.
\]
After retaining the true stopped height increment in the martingale tangent, the complete mark expression, before any removal, is
\[
 b(y)\,[G'\tau(H')-G\tau(H)-G\tau_H(H)\Delta H].
 \tag{11}
\]
The ordinary favorable clock term \(-bG\tau_H\,dK\) and adverse
\(bG\tau_He_jdt\) remain outside (11).

If this receiver is killed, its actual removal is exactly
\(-b(y)G'\tau(H')\). Adding it to (11) gives
\[
 \boxed{\quad
 b(y)G\tau(H)
       \left[\frac{m\Delta H}{g-H}-1\right].
 \quad}                                                     \tag{12}
\]
Thus every killed mark satisfying
\[
 \Delta H\ge\frac{g-H}{m}
 \tag{13}
\]
has NONNEGATIVE net native mark current. This conclusion needs no bound on \(b(y)\). In particular, a true gray crossing \(H'\ge g\) obeys (13) and contributes at least
\((m-1)bG\tau(H)\). An opposite-color receiver is NOT automatically in this case: its folded \(H'\) may be close to zero, even when its raw own height \(Y_i'\) is close to one.

The cancellation also holds if (11) was first split into its FNH nonnegative Fenchel reserve and inverse-kernel term: the receiving \(G'\tau(H')\) in the complete reserve is the same receiving value removed at death. Estimating those two occurrences separately loses this exact simplification.

For a linear history factor \(B(C)=B_0+B_1C\), \(B_0,B_1\ge0\), first hold \(C=C_-\) in (11). The true additional receiver birth is
\[
 bG'\tau(H')B_1\Delta C.
\]
Its sum with the removal
\(-bG'\tau(H')B(C')\)
is \(-bG'\tau(H')B(C_-)\). Hence (12) is simply multiplied by \(B(C_-)\). The optional history birth of a record killed at that same mark is not a second positive payment.

The identities are pathwise at every original marked stopping receiver. The marked sending indicator is \(1_{\{t\le S\}}\), not a convention which suppresses the terminal mark. They may first be integrated on finite annuli and with positive color regularization. The nonnegative contribution in (12)--(13) then passes by localization and Fatou. No finite value is assigned separately to two potentially divergent receiver terms.

## 5. The exact remaining death measure

For killed marks not covered by (13), the remaining negative part is the sender-weighted measure
\[
 b(y)G\tau(H)
 \left(1-\frac{m\Delta H}{g-H}\right)_+
 1_{\{\text{this mark kills}\}}\,q(w)\nu(dw)\,dt .
 \tag{14}
\]
For \(0\le\Delta H<(g-H)/m\) the multiplier in parentheses is at most one. Negative increments retain their full additional factor; they are not clipped. Continuous clock-gate deaths and initial population atoms also remain exact removals and are not covered by (12).

Finally, (12) is not a license to keep DFG's full frozen incoming gain while discarding the corresponding actual mark. The physical frozen term \(G'\tau(H)\) is a different expression from the true killed receiver. Any use of (12) together with DFG must write the complete signed difference and retain every missing incoming gain. The large-positive-mark cancellation is a native refinement, not a proof of that remaining transfer.

### Scope

The delayed-source lemma supplies a correct geometric pure-color face for low TRUE receipts. The killed-mark lemma supplies a correct receiver-free nonnegative part of the complete current. The moderate/negative killing measure (14), continuous gates, true high-height delayed receipts, and the full frozen-row comparison remain open obligations.


Version 2 separates the raw own height used only in cross-time color geometry from the native folded height used in every semimartingale tangent and receiving cancellation. The v1 source is `c632d00afbaaa12bec28482bc1ab13ccb304682b`; the correction prevents an invalid application of the large-positive folded-increment criterion to an opposite-color receipt. The two displayed lemmas are unchanged when stated with their correct variables.
