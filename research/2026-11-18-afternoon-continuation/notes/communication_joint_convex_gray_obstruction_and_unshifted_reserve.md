# JGH30 — Common gray zero forbids joint convexity; the untapered shifted hinge has an exact native reserve

**18 November 2026, version 1.** Two elementary structural results and one same-law baseline budget. The first is an obstruction to a proposed proof shortcut, not to the target theorem. The second explains why untapered shifted hinges have a stronger native algebra than a common gray-zero taper. The genuine gray receiving problem for the untapered loss remains open.

Sources: VHP30 `3ceca443914ede5043cb4bc14407d4ab7cf0c9e7`; EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`; TPG30 `8c71fd220d143c1c69d4d6821e0a279fa8c14284`; CRF30 `6155d58c3a40212084c9c2c6780911535a878a0e`; BGS30 v2 `3731817f0b410dea1d7c3945bef981f0535c2523`. Root supplied the common-gray convexity obstruction; the exact reserve and baseline calculation below were reconstructed here.

## 1. A finite jointly convex loss with a common zero half-space cannot depend on the decision

Let \(F:\mathbb R^n\times\mathbb R\to[0,\infty)\) be finite and jointly convex. Suppose
\[
 F(t,h)=0\qquad\hbox{for every }t\in\mathbb R^n,\ h\ge1.
 \tag{1}
\]
Then \(F(t,h)\) is independent of \(t\) on its whole domain.

Indeed, fix \(h<1\) and \(t_0,t_1\). For \(0<\lambda<1\), set
\[
 h_\lambda={h-(1-\lambda)\over\lambda}<h,\qquad
 t_\lambda={t_1-\lambda t_0\over1-\lambda}.
\]
Then
\((t_1,h)=\lambda(t_0,h_\lambda)+(1-\lambda)(t_\lambda,1)\), so
\[
 F(t_1,h)\le\lambda F(t_0,h_\lambda).
\]
Finite convex functions are continuous at interior points. Let
\(\lambda\uparrow1\) to obtain \(F(t_1,h)\le F(t_0,h)\), and interchange \(t_0,t_1\).

The proof needs only the complete zero hyperplane \(h=1\). It also applies if one proposes that a positive root \(L^{1/q}\) be jointly convex in the unbounded logarithmic decision and height. Thus a nontrivial decision-dependent loss with a common literal gray zero cannot have that global joint-convexity property.

This does not contradict CRF30. CRF proves convexity in HEIGHT for each fixed decision, which is enough for its receiving Fenchel identity. It does not claim joint convexity in the decision.

## 2. The untapered shifted hinge has a global finite joint reserve

Let
\[
 \Phi(t,h)=(e^t-h)_+^m,\qquad m\ge2,\qquad b=e^t,
\]
and let \((t+s,h')\) be an arbitrary finite receiver. Write
\[
 D=b(b-h)_+^{m-1},\qquad \psi(s)=e^s-1-s.
\]
Convexity of \(x\mapsto x_+^m\) gives
\[
 \begin{split}
 &\Phi(t+s,h')-\Phi(t,h)-\Phi_h(t,h)(h'-h)
                         -mD\,s\\
 &\qquad\ge
 m(b-h)_+^{m-1}\,[b(e^s-1)-(h'-h)]
       +m(b-h)_+^{m-1}(h'-h)-mD s\\
 &\qquad= mD\,\psi(s)\ge0 .
 \end{split}
 \tag{2}
\]
This is a complete finite receiving inequality. The height may cross either side of zero or the hinge. No Taylor-small mark or assumed correlation of decision and height is used.

Equivalently, \((t,h)\mapsto(e^t-h)_+^m\) is jointly convex, and (2) retains the additional exponential decision remainder beyond its logarithmic tangent. At an active smooth point,
\[
 \Phi_{tt}=mb(b-h)^{m-2}(mb-h),\quad
 \Phi_{th}=-m(m-1)b(b-h)^{m-2},\quad
 \Phi_{hh}=m(m-1)(b-h)^{m-2}.
\]
Its exact Schur complement is
\[
 \boxed{\qquad
 \Phi_{tt}-{\Phi_{th}^2\over\Phi_{hh}}
       =mb(b-h)^{m-1}=\Phi_t .
 \qquad}                                                   \tag{3}
\]
For \(h\le0\),
\[
 1\le{\Phi_{tt}\over\Phi_t}
      =1+(m-1){b\over b-h}\le m.
\]
Consequently minimizing the local joint quadratic form over an arbitrary native height gradient retains at least \(1/m\) of the frozen decision quadratic form. This is a local diagnostic only; the finite inequality (2) is the stronger exact statement available before taking a derivative limit.

At positive active heights \(h\uparrow b\), the displayed elasticity is unbounded. One must not extend the uniform \(1/m\) statement there without an additional argument. In addition, (2) does not itself prove all the Gaussian profile geometry needed for EXF when positive heights are present.

## 3. What baseline subtraction costs on the actual law

Use a genuine source-free modified folded height from BGS,
\[
 d\widetilde H=d\widetilde M-d\widetilde K,\qquad
 \widetilde K\ \hbox{increasing},
\]
with one true original-path stop \(S\). Set
\[
 B(\widetilde H)=((-\,\widetilde H)_+/g)^m.
\]
Its exact convex Itô--Meyer formula contains the positive native measure
\[
 dN_B=(-B_H)\,d\widetilde K
       +\sum_{\rm original\ marks}
          [B(\widetilde H')-B(\widetilde H)
                          -B_H(\widetilde H)\Delta\widetilde H]
       +dC_B .
 \tag{4}
\]
The continuous convex measure \(dC_B\), if needed, is nonnegative. The original stopping mark and its actual receiving height are included.

At bounded localizations, expectation gives
\[
 E N_B([0,S])=E B(\widetilde H_S)-E B(\widetilde H_0)
 \le E\sup_{t\le S}B(\widetilde H_t).
 \tag{5}
\]
Uniform integrability from the corresponding true overshoot moment passes the localization. If
\[
 E(O_*+E_{\alpha,j}(T_*))^m\le(C_m\alpha)^m,
 \qquad g=\alpha A,
\]
then
\[
 E N_B([0,S])\le C_m A^{-m}.
 \tag{6}
\]
For a growing \(m\), retain its actual moment constant, e.g.
\((Cm/A)^m\), rather than treating it as structural.

The three-slot excess risk subtracts exactly \((1-p)B\) per original record from the un-subtracted shifted risk. This subtraction is decision-independent. Its observed output integral is just the native \(B\) expectation, because the actual observation kernel has total mass one. The original phase-generator, covariance-copy and auxiliary observation currents of this linear baseline integrate to zero; no first-variation or output-density floor is needed.

Accordingly, subtracting the baseline costs at most \((1-p)dN_B\) in the exact native current. At a genuine death, subtracting its receiving baseline gives a FAVORABLE correction to the excess current. A separate adverse receiving-baseline charge would count the same term with the wrong sign.

## 4. Horizon averaging does not attach an extra inverse age

Let \(0<\gamma<1\), and average over any observation horizons \(T\le T_*\). For the ONE native measure in (4), Tonelli gives
\[
 \begin{split}
 E\int_0^{T_*}\!\int_{0}^{T}
       (T-t)^{-\gamma}\,dN_B(t)\,dT
 &=E\int_0^{T_*}
       { (T_*-t)^{1-\gamma}\over1-\gamma}\,dN_B(t)\\
 &\le {T_*^{1-\gamma}\over1-\gamma}\,E N_B([0,T_*]).
 \end{split}
 \tag{7}
\]
Any fine-age cutoff only decreases the left side. Thus the decision-independent negative-height baseline in (6) is horizon-averaged for \(O(A^{-m})\) at fixed \(m,T_*\), without a factor \(r_f^{-\gamma}\) or an extra \(1/(T-t)\).

This observation does NOT apply to an arbitrary positive native error multiplied by an unbounded output first variation. Its validity here comes from the exact linear, decision-independent baseline and the normalization of the observation kernel.

## 5. Precise remaining tradeoff

The untapered shifted hinge has the strong finite joint reserve (2); the negative baseline has the paid native measure (4)--(7). However it has no common gray-zero threshold for all unbounded roots. Its true gray removal therefore still requires a separate exact argument. Positive-height Gaussian geometry also remains to be checked if one uses (2) outside the nonpositive-profile setting.

TPG instead has exact gray zero and the full BGS stopping ledger, but by Section 1 it cannot acquire a global joint-convexity proof in the decision and height. Its remaining native Fisher comparison must use the actual field, the shared color/height structure, or an integrated history estimate. Neither option may be replaced by the other without keeping its own receiving and profile obligations.
