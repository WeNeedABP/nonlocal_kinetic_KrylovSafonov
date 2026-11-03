# Combining the logarithmic heat with the original row before ellipticity

Date: 2026-11-03. Author: `/root/defect`.
Status: exact auxiliary identity and sharp frozen-response envelope;
independent audit requested. Abbreviation: HSE. This retains the smaller
Jordan mass and the actual original-row alignment. It does not bound the
remaining integral by the normalized profile energy.

## HSE1. Definitions on the same original population

Use LER's original balanced mixture, immutable bit I, terminal test F,
regularization delta, and its backward entropy-selected additive test u.
At every time and even mark pair, use LER's quantities

\[
 m={\phi_I'(u)\delta_w^2u\over2},\qquad
 r={q_- -q_+\over q_-+q_+},\qquad
 e=b(m)+\tfrac12\ell(r),
\]

where `b(m)=-log(1-m)-m`, `ell(r)=-log(1-r^2)`.
Here e is a pointwise heat density; it is not the terminal fidelity error
denoted e in LER1. In this note that terminal error is denoted epsilon_F.
Put

\[
 h=m+e={\delta_w^2\phi_I(u)\over2},\quad
 A=E m,\quad C=E e,\quad
 P=E m_+,\quad N=E m_-.
                                                        \tag{HSE1}
\]

All expectations are under the ORIGINAL pre-jump population. The label
I in both receiving evaluations is the source's immutable label. In
particular, these are not reference occupation averages. Let
`D=Lambda-lambda`. The selected row is a=lambda for A>=0 and a=Lambda
for A<=0; its value on A=0 has no effect on the following identities.

The exact density of `S_I-H_I` is

\[
                  R=a A-E(kh).                          \tag{HSE2}
\]

This follows by combining the drift and the paired heat BEFORE estimating
either term. The factor 1/2 from the centered generator is already in m
and h. All formulas below are pointwise in (t,w), then integrated against
`dt nu(dw)`.

## HSE2. Exact Jordan, extra-heat, and row-alignment decomposition

Set

\[
 Q=E\min(e,m_-),\qquad
 C_{\rm row}=E[(k-\lambda)h_++(\Lambda-k)h_-]\ge0.
                                                        \tag{HSE3}
\]

Then the following is an EXACT identity:

\[
 \boxed{\quad
 R=D\min(P,N)-\lambda C-D Q-C_{\rm row}.
 \quad}                                                 \tag{HSE4}
\]

One direct proof starts with the sharp entropy-curvature box envelope

\[
 E(kh)=\lambda E h_+-\Lambda E h_-+C_{\rm row}.
\]

Since h=m+e and e>=0,

\[
 E h_-=N-Q,\qquad E h_+=P+C-Q.
                                                        \tag{HSE5}
\]

Also `a A=min(lambda A,Lambda A)`, with A=P-N. Substitution proves
HSE4. Alternatively, the original drift alone obeys the exact identity

\[
 aA-E(km)=D\min(P,N)
             -E[(k-\lambda)m_++(\Lambda-k)m_-],
\]

and the elementary pointwise equality

\[
\begin{split}
 k e+(k-\lambda)m_++(\Lambda-k)m_-
 ={}&\lambda e+D\min(e,m_-)\\
   &+(k-\lambda)h_++(\Lambda-k)h_-
\end{split}                                             \tag{HSE6}
\]

gives the same result. HSE6 can be checked separately on m>=0,
m<0<=h, and h<0.

Thus retaining the heat before applying ellipticity supplies an extra
nonnegative payment `D Q`, beyond the coarse bound obtained by subtracting
only lambda times the heat from the smaller relative-curvature mass.
The remaining original-row payment is explicit as well. None of these
terms is an independently chosen receiving row.

## HSE3. The sharp frozen-response envelope

If only the joint source geometry (m,e) and the box `lambda<=k<=Lambda`
are retained, the largest possible R is

\[
\begin{split}
 B
 &=D\min(P,N)-\lambda C-D Q\\
 &=\min\{D E h_- -\lambda C,
          D E h_+ -\Lambda C\}.
\end{split}                                             \tag{HSE7}
\]

It is attained by the even source row k=lambda on h>0 and k=Lambda on
h<0. Hence HSE7 is the sharp box envelope for this frozen response.
It is strictly smaller than `D min(P,N)-lambda C` whenever D>0 and
the population gives positive mass to negative m with positive heat.

This does NOT assert numerical domination of LER's actual quantity
`J_I-H_I` by B: LER's H_I contains the actual k, whereas B maximizes
over the allowed k. The exact quantity dominated by B is the actual
signed entropy excess R, and its exact gap is C_row. The advantage of
HSE4 is that the original row and its sign alignment are never forgotten.

## HSE4. Which curvature can remain unpaid depends on its mean sign

Let `kappa=Lambda/lambda>1`. Write `ell=ell(r)`.
If A<=0, the second expression in HSE7 applies:

\[
       B=E[D h_+-\Lambda e].                     \tag{HSE8}
\]

For m<=0 its integrand is nonpositive. For m>0 it is

\[
 Dm-\lambda e
   =\Lambda m+\lambda\log(1-m)-{\lambda\over2}\ell.
                                                        \tag{HSE9}
\]

Consequently it can be positive only when

\[
 0<m<m_\kappa,\qquad
 \ell<2[\kappa m+\log(1-m)],
                                                        \tag{HSE10}
\]

where m_kappa is the nonzero root of
`-log(1-m_kappa)=kappa m_kappa` in (0,1).

If A>=0, the first expression applies:

\[
       B=E[D h_- -\lambda e].                    \tag{HSE11}
\]

For m>=0 its integrand is nonpositive. For m=-x<0, it is nonpositive
when h>=0; when h<0 it equals

\[
 Dx-\Lambda e
   =-\lambda x+\Lambda\log(1+x)-{\Lambda\over2}\ell.
                                                        \tag{HSE12}
\]

Thus positivity is possible only when

\[
 0<x<n_\kappa,\qquad
 \ell<2[\log(1+x)-x/\kappa],
                                                        \tag{HSE13}
\]

where n_kappa is the unique positive root of
`log(1+n_kappa)=n_kappa/kappa`.
The inequality in HSE13 itself implies h<0, since
`log(1+x)-x/kappa < log(1+x)`.

This is a two-sided improvement of the earlier one-sided geometry.
Only centered relative curvature of the OPPOSITE sign from its population
mean can contribute positively. Relative curvatures of sufficiently large
magnitude in either direction are heat-paid at every fixed contrast.
Receiver asymmetry further shrinks both unpaid regions.

The possible positive integrands in HSE9 and HSE12 have finite maxima:

\[
 \max_{0<m<1}[\Lambda m+\lambda\log(1-m)]
     =\lambda(\kappa-1-\log\kappa),
\]

\[
 \max_{x>0}[-\lambda x+\Lambda\log(1+x)]
     =\lambda[\kappa\log\kappa-\kappa+1].
                                                        \tag{HSE14}
\]

These uniform height bounds do not give an integrable total bound by
the infinite mark mass. The centered small-mark behavior must still be
retained. At fixed alpha and delta, integrability of every term follows
from LER/BOR: Q<=C and Q<=N, `|h|<=|m|+e`, and both centered response
and total heat are integrable. No first-increment positive part is used.

## HSE5. An exact normalized-law obligation

Integrating HSE4 and using the exact LER ledger gives

\[
 I_\delta-T_\delta
  =\int[D\min(P,N)-\lambda C-DQ-C_{\rm row}]\,dtd\nu.
                                                        \tag{HSE15}
\]

For MRP terminal F=c(1,.), delta=alpha, and actual fidelity
epsilon_F=O(alpha), the left side is at least

\[
 {m_*\over2(1+2\alpha)}-C\alpha\log(e/\alpha).
                                                        \tag{HSE16}
\]

Thus any sharp normalized failure must carry a definite amount of the
unpaid opposing curvature described in HSE10/HSE13, after subtraction
of the explicit original-row alignment payment. Large log-relative
receiving changes and the row's failure to align with adverse entropy
curvature cannot supply that deficit.

The actual source and original jump-energy data have not yet bounded
the integral in HSE15. In particular, the frozen cosine calibration in
LER6 still gives positive B of order its small amplitude while the heat
and Q have order amplitude squared. It can attain the row envelope by
choosing k at its two allowed extremes according to the sign of h.
This remains a frozen one-color response calibration, not an actual
normalized opposite-anchor counterexample.

## HSE6. Optional label separation and its scope

BOR's endpoint overlap holds even for two different deterministic
additive references. One may therefore carry out the LER/HSE backward
selection separately on each original label law, using phi_0 and phi_1,
and average the resulting exact identities. The smaller Jordan masses
then involve only sources within each label. The common terminal F and
the actual original laws stay fixed; the two additive continuations
generally change. No numerical monotonicity between the two selected
constructions is claimed.

For a FIXED common test, the purely algebraic amount of cross-label
cancellation can be written exactly. If A_i=P_i-N_i are the two branch
responses, then

\[
\begin{split}
 &\min(P_0+P_1,N_0+N_1)
       -\min(P_0,N_0)-\min(P_1,N_1)\\
 &\hspace{12mm}=\tfrac12(|A_0|+|A_1|-|A_0+A_1|)\ge0.
\end{split}                                             \tag{HSE17}
\]

This identity explains the source of a possible improvement but does
not transfer unchanged tests through a new backward selector.

Sources: LER `defect_label_entropy_relative_jump_geometry.md`, frozen
`6dabd2c15a7658d4655ea23a3d71ff0f85bf1424`; audited BOR
`root_backward_original_law_reference.md`, frozen
`cd1e99a4e8b648b3cf5dd735635c72c5d169aec9`. HSE2--17 are derived here.
