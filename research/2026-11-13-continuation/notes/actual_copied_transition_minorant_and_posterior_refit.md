# A derivative-free copied-transition minorant with its exact posterior refit

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **CTM**, version 1.
Status: actual-law copied-density comparison and risk/refit consequence;
independent audit requested. No zero-copy terminal overlap is claimed.

BSC gives an L1 focal comparison. Here the existing TBC/TGL kernel
also supplies a pointwise LOWER comparison for the actual continuation.
All physical jumps remain. This is compatible with the saved singular
terminal examples because a positive independent copy is retained.

## 1. Same Student natural law and same tempered copy

Use the actual conservative Student natural law Q of NLA/GSR:
\[
 Q(t,x,v,w)=q(t,x,v,w)\frac{g(v+w)}{g(v)},\qquad
 g(v)=c\langle v\rangle^{-n-\sigma}.
\]
The original q is increment-even and structurally bounded above and
below. Its true symmetric-PV convention, or equivalently its canonical
odd compensated drift, is retained. The full large-mark rate is uniformly
bounded. On |w|<=1,
\[
 |Q^{e}(w)|\le C,\qquad |Q^{o}(w)|\le C|w|.
 \tag{CTM1}
\]

Let k_tau be the EXACT independent TBC density, with scale
\(a_\tau=\tau^{1+1/\sigma}\), and fixed amplitude A0>0. Its copy generator
is the symmetric row \(A_0\ell(w)\nu(dw)\), with
\(\ell(w)=\langle w\rangle^{-n-\sigma}\). TGL proves
\[
 \int\ell(w)|\delta_{\tau w}^2k_\tau(y)|\nu(dw)
       \le C k_\tau(y)/\tau,
\]
\[
 \int_{|w|\le1}|w||k_\tau(y+\tau w)-k_\tau(y)|\nu(dw)
       \le C k_\tau(y)/\tau.
 \tag{CTM2}
\]
These pointwise absolute estimates, not only L1 estimates, are used below.

## 2. A positive copied subsolution along one actual leg

Fix a starting phase (x,v) at physical time s, a leg length a>=0,
and remaining copy time tau>0 with tau+a<=1. Put
\(b_r=\tau+a-r\), 0<=r<=a, and for a fixed output y set
\[
 F_r(x',v')=k_{b_r}(y-x'-b_rv').
 \tag{CTM3}
\]
The explicit derivative of the ballistic center cancels the kinetic
transport pathwise. The remaining local action is
\[
 (\partial_r+A^Q_{s+r})F_r
   = L^{foc}_{Q,b_r}k_{b_r}
            -L^{foc}_{A_0\ell,b_r}k_{b_r}.
 \tag{CTM4}
\]
Both focal operators shift their argument by b_r w. CTM4 contains the
full actual natural row and the actual TBC copy derivative once each.

On |w|<=1, CTM1, even pairing, the odd first difference, and CTM2 give
an ABSOLUTE bound C F_r/b_r for the difference in CTM4.
On |w|>1, the physical gain is nonnegative and its loss is at most
C F_r by the actual uniformly bounded natural tail rate. The full
absolute copy tail is at most C F_r/b_r by CTM2. Therefore
\[
 (\partial_r+A^Q_{s+r})F_r\ge-\frac C{b_r}F_r
 \tag{CTM5}
\]
uniformly in phase, time, and the measurable original row. No derivative
of q or coefficient modulus enters C.

Apply actual Dynkin/localization on the positive b strip. The focal
cancellation avoids any separate unbounded velocity drift. All finite
symmetric annuli pass by CTM2 and the finite natural tail. The resulting
expectation m(r)=E_(s,x,v)F_r(X_(s+r),V_(s+r)) satisfies
\(m'(r)\ge-Cm(r)/b_r\) in its integrated sense. Gronwall yields
\[
 \boxed{\quad
 E_{s,x,v}\!
  \left[k_\tau(y-X_{s+a}-\tau V_{s+a})\right]
 \ge
 \left(\frac{\tau}{\tau+a}\right)^C
 k_{\tau+a}(y-x-(\tau+a)v).
 \quad}
 \tag{CTM6}
\]
For arbitrary measurable nonnegative output tests the corresponding
measure inequality follows by Tonelli. The same inequality holds
fiberwise with any unchanged original birth coordinate and immutable
label, then after any finite positive mixing of starting phases.

In particular, if a<=A*tau, CTM6 has a fixed structural positive
factor c_A=(1+A)^(-C). No no-proposal event at an arbitrarily small
core cutoff is used.

## 3. An independent critical-scale path check

The sign and scale in CTM6 can also be checked directly. For
ell=tau^(1/sigma), split actual jumps at ell. Rewriting the TRUE
canonical generator with this cutoff gives small drift
\[
 b_{\le\ell}
   =\int_{|w|\le\ell}wq
         \left(\frac{g(v+w)}{g(v)}-1\right)\nu(dw),
 \qquad |b_{\le\ell}|\le C\ell^{2-\sigma}.
 \tag{CTM7}
\]
One must subtract the compensation of ell<|w|<=1; retaining the old
b_sm unchanged would be incorrect.

The physical rate of |w|>ell is at most C ell^(-sigma).
A dominating independent proposal clock therefore has no proposal
over a<=A*tau with probability at least e^(-C A). Conditional on that
event the bounded-jump martingale has maximal second moment at most
C a ell^(2-sigma), and its drift is at most C a ell^(2-sigma).
Consequently, with another structural positive probability,
\[
 \sup_{0\le r\le a}|V_{s+r}-v|\le C_A\ell .
\]
The actual focal displacement from x+(a+tau)v is then at most
C_A(tau+a)ell, comparable to the intrinsic copy scale a_tau.
TBC's relative first score compares the two translated k_tau
densities. TGL's sharp form
\[
 k_\tau(y)\asymp a_\tau^{-n}
 \langle y/a_\tau\rangle^{-n-\sigma}
 \langle y/\tau\rangle^{-n-\sigma}
\]
also gives k_tau comparable to k_(tau+a) for a/tau bounded.
This proves the same fixed-factor minorant by a genuine full-law event.
It is only a check; the stronger all-a power form is CTM6.

## 4. The exact homogeneous risk and refit consequence

Let a finite two-color starting law be given. Denote by rho_i the
actual output at physical time s+a with copy H_tau, and by sigma_i
the initial output with H_(tau+a). CTM6 says, for BOTH colors,
\[
 \rho_i\ge c\,\sigma_i,\qquad
 c=(\tau/(\tau+a))^C.
\]
Let u_rho and u_sigma be their OWN binary posteriors, and B the
homogeneous Brier risk. The same-predictor loss comparison and the
exact least-squares decomposition give
\[
 \begin{split}
 B(\rho)
 &=\operatorname{Loss}_{u_\rho}(\rho)\\
 &\ge c\,\operatorname{Loss}_{u_\rho}(\sigma)\\
 &=c\left\{B(\sigma)
      +\int(\sigma_0+\sigma_1)|u_\rho-u_\sigma|^2\right\}.
 \end{split}
 \tag{CTM8}
\]
Thus the posterior refit is kept explicitly:
\[
 \int \sigma\,|u_\rho-u_\sigma|^2
       \le c^{-1}B(\rho)-B(\sigma).
 \tag{CTM9}
\]
No comparison of decoders under weak path convergence is used.

For an actual SAC additive source birth, restrict its receiver mark
to |w|<=C0*ell, a set of fixed positive Gamma_ell mass, when
ell=tau^(1/sigma) and a/tau is bounded. Its added focal translation
has intrinsic-copy size. TBC's relative score therefore gives the
same CTM8 conclusion, with a smaller structural c, relative to the
ordinary parent output before that true source mark. The full
postarrival continuation remains the actual Q law. This does not
delete the other source marks or later jumps; it extracts a positive
submeasure of that actual source contribution.

## 5. What the critical-source test does and does not yield

CTM8 is a quantitative comparison of actual copied experiments,
including a genuine refit debit. It gives a direct way to compare a
critical-age source descendant with its earlier focal observation.

It does not make the current source loss equal to the ordinary
current loss. Repeating a fixed-ratio CTM6 comparison across logarithmic
scales multiplies the factors and gives precisely a POWER clock,
\((\tau/\tau_0)^C\). A function of that order has a finite logarithmic
integral. Thus the established LFB/MCS fine budget alone does not
contradict this minorant.

In the h=M*tau source regime, selecting actual source ages comparable
to tau carries weight of order 1/M. Increasing M makes the positive
source and column gluing errors small, but also weakens this extracted
source submeasure. No uniform source contraction or payment of the
remaining physical covariance follows from that selection.

The theorem is expressly about a POSITIVE TBC copy floor. It asserts
neither spatial endpoint overlap after the copy is removed nor an
upper density bound, so it does not contradict the saved FTS/CSI
endpoint obstructions. A closing application would need to connect
the CTM9 refit to the actual unpaid physical/source signed current.
That connection remains open.

Exact sources:
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- TGL e667ac43b34b61b50d2e313fbb5fff8040d355d8 and its scoped audit
  723968ea603e80ce7c9e381fa7f827ec5cfe0ae8.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4 and NLA v2
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 for the actual law.
- BSC v2 88882729ae4723847f06e644d59d3a4c33dbae9e for the earlier
  L1 focal comparison and exact source chronology.
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df for the true
  additive source used only in the final paragraph of Section 4.
