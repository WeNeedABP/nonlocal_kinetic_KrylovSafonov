# PFL30 — A positive periodic-average lifetime bound for constant-row stripes

**18 November 2026, version 1. Status: exact restricted future-strip diagnostic.**
This extends TFG30's single transported Fourier mode to an arbitrary
spatial stripe profile after a positive velocity-period average.
The original row is constant. It does not establish a lifetime bound
for the unrestricted variable-row problem or estimate an actual native
current under arbitrary evolving populations.

Sources: TFG30 `fbdc887661338faea9fc86d670a6043427ab7618`,
`notes/root_transported_fourier_mode_future_lifetime.md`, and its
independent forecast review; MNO30 `f829a1083cbd88952fd6c35e2e6d4f5fc8a480b2`;
FOS30 v2 `351964023851c6467663191f91c52c91f5a537a5`.
The exact running orientation is \(TW+\lambda L_\sigma W=e\).

## 1. Scope and free coordinates

Work in one space and velocity dimension, with \(0<\sigma<2\), and
\[
 L_\sigma f(v)=\frac12\int_{\mathbb R}
       [f(v+w)+f(v-w)-2f(v)]|w|^{-1-\sigma}dw.
\]
Let \(W\) be a bounded classical solution on \(0\le t\le T\) of
\[
 (\partial_t+v\partial_x)W+\lambda L_\sigma W=e.
 \tag{1}
\]
Set
\[
 b=x-tv,\qquad Y(t,b,v)=W(t,b+tv,v).
\]
Assume that \(Y(t,\cdot,\cdot)\) has spatial period \(\epsilon>0\)
and velocity period \(P>0\) throughout the strip. Equivalently, the
future \(W\) has the two time-dependent lattice periods
\[
 W(t,x+\epsilon,v)=W(t,x,v),\qquad
 W(t,x+tP,v+P)=W(t,x,v).
 \tag{2}
\]
These are explicit future hypotheses. They are satisfied by the usual
constant-row Fourier-mode realizations, but are not inferred here from
a single-time jet alone. The forcing has the corresponding periods.

The chain rule and the actual velocity mark give, respectively,
\[
 \partial_tY=(\partial_t+v\partial_x)W,\qquad
 (x,v+w)\longleftrightarrow(b-tw,v+w).
\]
Consequently
\[
 \partial_tY+
 \frac{\lambda}{2}\int
       [Y(t,b-tw,v+w)+Y(t,b+tw,v-w)-2Y(t,b,v)]
                     |w|^{-1-\sigma}dw
       =\widetilde e(t,b,v).
 \tag{3}
\]
The sign of the spatial displacement is important. There is no
change of the original backward running orientation.

All calculations are valid for the complete stable operator.
On the compact phase torus, the paired small-mark integrand is bounded
by \(C_Tw^2\), and the large-mark integrand is bounded. Hence Fubini is
legitimate for every \(\sigma<2\).
No first moment of a stable random velocity is assumed. The free-coordinate
identity is deterministic; even in a path interpretation the ordinary
integral \(\int_0^tV_sds\) exists pathwise for a càdlàg velocity on compact
time intervals, without asserting \(E|V_s|<\infty\).

## 2. Exact positive velocity averaging

Define the probability average
\[
 \overline Y(t,b)=\frac1P\int_0^P Y(t,b,v)\,dv,\qquad
 \overline e(t,b)=\frac1P\int_0^P\widetilde e(t,b,v)\,dv.
\]
For every real \(w\), velocity periodicity gives
\[
 \frac1P\int_0^P Y(t,b-tw,v+w)\,dv
       =\overline Y(t,b-tw).
\]
Averaging (3) therefore yields the exact closed equation
\[
 \partial_t\overline Y+
       \lambda t^\sigma L_\sigma^{\,b}\overline Y
       =\overline e.
 \tag{4}
\]
At \(t=0\) the second term is zero; no division by \(t^\sigma\) at zero
has been made.

Normalize the spatial period by \(b=\epsilon\xi\) and put
\[
 F(t,\xi)=\overline Y(t,\epsilon\xi),\qquad
 s(t)=\frac{\lambda t^{1+\sigma}}
                     {(1+\sigma)\epsilon^\sigma}.
 \tag{5}
\]
Then
\[
 \partial_tF+s'(t)L_{\sigma,\mathbb T}F
          =\overline e(t,\epsilon\xi),                  \tag{6}
\]
where \(\mathbb T=\mathbb R/\mathbb Z\).
For zero forcing this is the backward stable equation with effective
time \(s(t)\), for an arbitrary periodic initial profile.

## 3. A full-mark contraction and the backward sign

The stable generator on the unit circle has periodized jump density
\[
 K_\sigma(z)=\sum_{n\in\mathbb Z}|z+n|^{-1-\sigma},
       \qquad -1/2<z<1/2 .
\]
Its two terms \(n=\pm1\) show that
\[
 K_\sigma(z)\ge j_\sigma,\qquad
 j_\sigma=2(3/2)^{-1-\sigma}>0.                         \tag{7}
\]
Thus
\[
 L_{\sigma,\mathbb T}
       =j_\sigma(\Pi-I)+L_{\rm rem},
\]
where \(\Pi\) is probability averaging on the circle and
\(L_{\rm rem}\) is a translation-invariant Markov generator with
nonnegative jump density \(K_\sigma-j_\sigma\).
The two parts commute and \(P_s^{\rm rem}\Pi=\Pi\). Hence the genuine
forward stable semigroup satisfies
\[
 P_s=e^{-j_\sigma s}P_s^{\rm rem}
                    +(1-e^{-j_\sigma s})\Pi,
\]
and therefore
\[
 \operatorname{osc}(P_s f)
       \le e^{-j_\sigma s}\operatorname{osc}(f).          \tag{8}
\]
This retains all marks; the uniform averaging component is extracted
from the true periodized kernel.

For a solution of the BACKWARD equation (6),
\[
 F(0)=P_{s(t)}F(t)
       -\int_0^t P_{s(u)}
            [\overline e(u,\epsilon\,\cdot)]\,du .
 \tag{9}
\]
One can verify the sign by differentiating
\(P_{s(t)}F(t)\): the two generator terms cancel and its derivative
is \(P_{s(t)}\overline e(t)\).
Combining (8) and (9) gives
\[
 \boxed{\quad
 \operatorname{osc}\overline Y(0)
 \le e^{-j_\sigma s(t)}
          \operatorname{osc}\overline Y(t)
          +2\int_0^t\|e(u)\|_\infty\,du .
 \quad}                                                  \tag{10}
\]
The average is positive, so every upper/lower range bound on \(W(t)\)
also bounds \(\overline Y(t)\).

## 4. Sharp-upper-modulus consequence and the stripe lifetime

Suppose the whole future family has the global same-time upper modulus
\[
 |W(t,z)-W(t,z')|
       \le d_{\rm kin}(z,z')^\alpha,\qquad
 d_{\rm kin}=\max\{|v-v'|,\ |x-x'|^{1/(1+\sigma)}\}.
 \tag{11}
\]
Any two values of \(Y(t)\) can be represented on
\([0,\epsilon]\times[0,P]\). Their corresponding physical phase points
have
\[
 |\Delta v|\le P,\qquad |\Delta x|\le\epsilon+tP.
\]
Thus, with
\[
 D_t=\max\{P,(\epsilon+tP)^{1/(1+\sigma)}\},
\]
\[
 \operatorname{osc}\overline Y(t)
       \le\operatorname{osc}Y(t)\le D_t^\alpha.           \tag{12}
\]
This uses the actual time-dependent lattice (2), not a fixed phase box
at later times.

Assume zero forcing and
\[
 \operatorname{osc}\overline Y(0)\ge1-C_0\alpha G,
       \qquad C_0\alpha G\le1/2.
\]
Then (10)--(12) imply
\[
 j_\sigma s(t)
       \le \alpha\log D_t-\log(1-C_0\alpha G)
       \le\alpha\log_+D_t+2C_0\alpha G.                 \tag{13}
\]
If \(D_t<1\), retaining its negative logarithm only improves the bound.

For the actual MNO initial stripe field,
\[
 \overline Y(0,b)
   =G_\kappa\alpha+c\alpha\eta a
       +\chi(b/\epsilon)
               [1-2G_\kappa\alpha-c\alpha a(1+\eta)],
\]
so
\[
 \operatorname{osc}\overline Y(0)
        =1-2G_\kappa\alpha-c\alpha a(1+\eta).             \tag{14}
\]
Here \(\epsilon=\kappa^{-3}\), \(P=2\pi/\kappa\), and
\(G_\kappa=O(\log\kappa)\).
For a fixed polynomial upper bound on the physical horizon,
\(\log_+D_t=O(\log\kappa)\). Equations (5), (13), and (14) give
\[
 \boxed{\quad
 t\le C\,[\,\alpha\log\kappa\,
                      \epsilon^\sigma\,]^{1/(1+\sigma)} .
 \quad}                                                  \tag{15}
\]
Constants may depend on the fixed tuple, the stripe profile, the
declared polynomial horizon bound, and \(c,a,\eta\), but not on alpha.

At fixed nonzero \(\kappa\), the permitted lifetime tends to zero with
alpha. Thus this constant-row free-periodic stripe snapshot cannot
satisfy the sharp upper modulus on a fixed positive future strip.
With a bounded source, (10) gives the corresponding exact correction;
a source sent to zero first cannot supply a fixed missing oscillation.

This is a general periodic-average statement. It does not require
that \(\chi\) be a single sine or cosine. TFG's exact amplitude formula
is sharper for one pure mode and also uses only two compact range
values; PFL instead uses the positive full velocity-period average
and the future free-periodic modulus.

## 5. The precise obstruction to extending this calculation to rough rows

If the original row in (3) is \(k(t,b+tv,v,w)\), rather than the
constant \(\lambda\), velocity averaging does not close (4).
Writing
\[
 \overline k(t,b,w)=P^{-1}\int_0^P k(t,b+tv,v,w)\,dv,
\]
the exact unpaired finite-annulus remainder after extracting the
candidate averaged operator is
\[
 {\cal C}(t,b)
 =\frac1P\int_0^P\int
   (k-\overline k)
   [Y(t,b-tw,v+w)-Y(t,b,v)]\,\nu(dw)\,dv .               \tag{16}
\]
Evenness in \(w\) permits pairing, but it does not make this
coefficient/profile covariance vanish. The velocity-period average
is not the actual native sender distribution. Consequently the
native estimate \(E\int A_W=O(\alpha\log T)\) cannot simply be
substituted into (16).

No time-integrated actual-law current estimate has been derived from
(15). In particular this note does not bound the entire evolving
native-current integral merely by multiplying its initial value by
a guessed lifetime. What survives is the exact constant-row future
diagnostic and the explicit variable-row term that a genuine
material/curvature argument would need to address.
