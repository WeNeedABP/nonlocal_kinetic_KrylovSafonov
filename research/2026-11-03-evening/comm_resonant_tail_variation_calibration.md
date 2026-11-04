# A bounded-forcing classical calibration with divergent averaged variation

Date: 2026-11-04. Construction proposed by `/root`; complete verification
and write-up by `/root/communication2`.
Status: complete auxiliary calibration; independent audit requested.
Abbreviation: RVB.

Even for a constant stable kernel, bounded classical solutions with
uniformly bounded forcing need not have a uniform bound on the ordinary
spatial or temporal total variation of their compact velocity average.
The explicit example below includes the entire stable tail. Its forcing
can tend to zero while both variations diverge. It does not have the
two-tag fidelity of a sharp failure family and is not a counterexample
to the requested Holder theorem or to a fixed-threshold variation bound.

## RVB1. Exact equation and globally defined classical functions

Fix dimension one, 0<sigma<2 and a constant k_0 in [lambda,Lambda].
Use the full translation-invariant operator

\[
 \mathcal L f(v)=\frac{k_0}{2}\int_{\mathbb R}
       [f(v+w)+f(v-w)-2f(v)]|w|^{-1-\sigma}dw.              \tag{RVB1}
\]

This is the increment-even stable-comparable kernel from the target,
with no cutoff. Put q=1+sigma and fix c=1/4. For N>=2 define

\[
 \delta_N=N^{-1/q},\qquad
 A_N(v)=\frac{1}{N\sqrt{(v-c)^2+\delta_N^2}},
\]

\[
 f_N(t,x,v)=\frac12+\varepsilon_N A_N(v)
                                \sin(N(x-ct)),
               \qquad 0<\varepsilon_N\le1/4.               \tag{RVB2}
\]

The functions are smooth on all of R^3. Since

\[
 \|A_N\|_\infty=N^{-1}\delta_N^{-1}=N^{-\sigma/q}\le1,
\]

they satisfy 1/4<=f_N<=3/4 globally. They therefore also equal their
clippings to [0,1]. Restricting them to the original time interval
and kinetic cylinder supplies globally bounded velocity-tail data.
There is no artificial extension across a spatial or velocity boundary.

Define the actual forcing by

\[
                 h_N=(\partial_t+v\partial_x)f_N-\mathcal L f_N.
                                                                  \tag{RVB3}
\]

Then f_N is a classical solution of the original forced equation with
this h_N and the same fixed kernel. The next section verifies a global
bound on h_N independent of N.

## RVB2. Full stable-generator and transport estimates

Let psi(y)=(1+y^2)^(-1/2), and let L_sigma be RVB1 with k_0=1. Both
psi and its second derivative are bounded. In particular one can use
||psi||_infinity<=1 and ||psi''||_infinity<=2. The near and far parts
give, uniformly in y,

\[
 \begin{split}
 \frac12\int|\delta_w^2\psi(y)|\,|w|^{-1-\sigma}dw
 &\le\frac{2}{2-\sigma}+\frac{4}{\sigma}
 =:C_\sigma<\infty.
 \end{split}                                                   \tag{RVB4}
\]

The first term uses |delta_w^2 psi|<=2|w|^2 on |w|<=1. The second
uses |delta_w^2 psi|<=4 on every |w|>1. Thus no finite first moment
of the stable tail, or integrability of psi itself, has been assumed.

The scaling identity is exact:

\[
 A_N(v)=N^{-1}\delta_N^{-1}
                        \psi((v-c)/\delta_N),
\]

\[
 L_\sigma A_N(v)
  =N^{-1}\delta_N^{-1-\sigma}
                (L_\sigma\psi)((v-c)/\delta_N)
  =(L_\sigma\psi)((v-c)/\delta_N),                            \tag{RVB5}
\]

because N delta_N^(1+sigma)=1. The same change of variables in the
absolute centered integral proves a uniform absolute-integrability
bound, not just cancellation in the signed operator. Consequently

\[
                       \|\mathcal L A_N\|_\infty\le k_0 C_\sigma.
                                                                  \tag{RVB6}
\]

At fixed t and x the sine factor is independent of velocity, so the
operator on f_N is exactly that factor times L A_N. The transport
term is

\[
 (\partial_t+v\partial_x)f_N
  =\varepsilon_N\frac{v-c}{\sqrt{(v-c)^2+\delta_N^2}}
                                         \cos(N(x-ct)).       \tag{RVB7}
\]

Its absolute value is at most epsilon_N on the entire phase space.
Combining RVB6--RVB7 proves

\[
 \boxed{\quad
       \|h_N\|_{L^\infty(\mathbb R^3)}
                     \le\varepsilon_N(1+k_0 C_\sigma).
 \quad}                                                       \tag{RVB8}
\]

In particular this bounds the forcing on the exact original domain.
All derivatives needed for classical interpretation exist for each
finite N. No uniform bound on their higher derivatives is claimed.

In fact RVB4--RVB5 also bound the operator with any measurable even
multiplier at most Lambda, replacing k_0 by Lambda in RVB8. The
constant kernel already suffices for the calibration and keeps the
forcing smooth.

## RVB3. Exact compact velocity average

Average over the same one-dimensional velocity ball used by OLU:

\[
 m_N(t,x)=\frac12\int_{-1}^1 f_N(t,x,v)dv
            =\frac12+\varepsilon_N a_N\sin(N(x-ct)),          \tag{RVB9}
\]

where the positive scalar coefficient is

\[
 a_N=\frac{1}{2N}
       \left[\operatorname{arsinh}\frac{1-c}{\delta_N}
              +\operatorname{arsinh}\frac{1+c}{\delta_N}\right].
                                                                  \tag{RVB10}
\]

Both endpoints stay away from the resonant velocity c. The elementary
expansion of arsinh at infinity yields

\[
              Na_N=\log(1/\delta_N)+O(1)
                     =\frac{\log N}{1+\sigma}+O(1).           \tag{RVB11}
\]

The logarithm comes from the off-resonant range
delta_N << |v-c| << 1, where A_N(v) is approximately
1/(N|v-c|). Keeping only a packet of velocity width delta_N would
lose this logarithm and give only bounded averaged variation.

## RVB4. Divergence on every fixed interior rectangle

Let J be any fixed bounded nondegenerate time interval in the original
interior, and B any fixed bounded nondegenerate spatial interval there.
Write

\[
             Q_N=\int_J\int_B|\cos(N(x-ct))|dxdt.
\]

The periodic function |cos| has mean 2/pi. Integration in x first
therefore gives, uniformly in t,

\[
       Q_N=\frac{2}{\pi}|J||B|+O(|J|/N).                    \tag{RVB12}
\]

For example, subtract its mean and integrate the resulting bounded
periodic primitive to see the stated error without any equidistribution
assumption. Since m_N is smooth, its ordinary section variations equal
the integrals of the absolute derivatives. Thus

\[
 \begin{split}
 \int_B\operatorname{Var}_J m_N(\cdot,x)dx
       &=\varepsilon_N c N a_N Q_N,\\
 \int_J\operatorname{Var}_B m_N(t,\cdot)dt
       &=\varepsilon_N N a_N Q_N.
 \end{split}                                                \tag{RVB13}
\]

For a fixed positive epsilon_N=epsilon, the exact leading asymptotics
are

\[
 \int_B\operatorname{Var}_J m_N(\cdot,x)dx
   =\frac{2\varepsilon c}{\pi(1+\sigma)}|J||B|\log N+O(1),
\]

\[
 \int_J\operatorname{Var}_B m_N(t,\cdot)dt
   =\frac{2\varepsilon}{\pi(1+\sigma)}|J||B|\log N+O(1).
                                                                  \tag{RVB14}
\]

Both diverge despite the uniform bounds on f_N and h_N and the fixed
constant kernel. More generally, any choice epsilon_N->0 with
epsilon_N log N->infinity has

\[
 f_N\longrightarrow1/2\text{ uniformly},\qquad
 h_N\longrightarrow0\text{ uniformly},
\]

while both variations still diverge. The choice
epsilon_N=min(1/4,(log N)^(-1/2)) is one explicit example.
One can obtain arbitrarily large prescribed variation by taking N
sufficiently large after fixing any positive forcing amplitude.

## RVB5. Compatibility with a positive Holder modulus

This example does not challenge Holder regularity. For every fixed
0<eta<=sigma/(1+sigma), the global Euclidean eta-Holder seminorm of
f_N-1/2 is bounded by C_eta epsilon_N uniformly in N.

Indeed the time and space oscillations have amplitude at most
epsilon_N N^(-sigma/(1+sigma)) and frequency of order N. Their eta
seminorm is at most C epsilon_N N^(eta-sigma/(1+sigma)). The velocity
factor has the same amplitude and scale delta_N, so its eta seminorm
is at most C epsilon_N N^((eta-sigma)/(1+sigma)). Both exponents are
nonpositive in the stated range. Combining the three coordinate
increments proves the claim. The background constant contributes no
seminorm.

Thus even a fixed positive Holder modulus, together with arbitrarily
small forcing, does not supply the ordinary BV upper bound sought
after TVD/VPD.

## Exact scope for the current research route

RVB excludes a generic upper bound for the raw total variations based
only on the fixed stable parameters, the bounded-solution and bounded-
forcing norms, and a fixed interior rectangle. It is a genuine
globally defined bounded-forcing classical PDE family, rather than an
instantaneous generator calibration.

The functions remain near 1/2 and have no opposite-anchor immutable
tag normalization. Their very small mean oscillations are also removed
by any fixed positive truncation threshold once N is large. Therefore
RVB does not contradict the newer fixed-threshold variation debts,
does not rule out an upper bound using the full sharp-family fidelity,
and does not refute the exact target. A useful upper estimate would
have to address the faithful, fixed-amplitude oscillations themselves
or another paid regularity quantity.
