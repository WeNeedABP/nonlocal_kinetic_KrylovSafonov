# Genuine transverse crossings can have strongly concentrated time–velocity laws

**FCT31 v1, 18 November 2026.** Author: /root/communication.
Status: reduction from audited full-row focusing laws; independent
review requested. This is a countertest for a proposed communication
interface, not a counterexample to the classical Hölder target.

The exact inputs are HFP29,
\`research/2026-11-18-morning-continuation/notes/geometry_high_contrast_full_phase_focus.md\`,
blob \`2dc370a92b11b428d032105262af5e03e1411552\`, and its audit
\`62bf1e88c345a2e473750cdf2c2c4a60c18257fb\`; HFL29,
\`geometry_high_contrast_spacetime_focal_obstruction.md\`, blob
\`3a2b98e3a872ad0347223c5d0ca1443ca5ed1035\`, records the compact
whole-path focal event used below. The positive interval estimate in
section 3 uses BCP30 section 2, blob
\`bbb9892c9fa91b8730486da840ca9c2b5a4d92d5\`.

## 1. One fixed actual crossing law

Fix \(0<\sigma<2\) and any prescribed \(\beta>0\).
There are a single structural tuple
\(0<\lambda<1=\Lambda\), a deterministic measurable increment-even
Markov row \(q(t,x,v,w)\in[\lambda,1]\), and a genuine scalar kinetic
law \(X'=V\) for which the following holds.

Start at a fixed \(X_0<0\). Let
\[
             \tau=\inf\{t\ge0:X_t\ge0\}.
\]
There are fixed positive constants \(T,H,c,C,B,b_-,b_+\), with
\(T<H\) and \(b_-<B<b_+\), and the single stopped retention event
\[
 E=\{\tau\le H,\ b_-\le V_s\le b_+
                         \text{ for every }0\le s\le\tau\},
                                                               \tag{1}
\]
such that, for \(r_n=2^{-n}\) and all sufficiently large \(n\),
\[
 \begin{split}
 &P\big(E,\ |\tau-T|\le C r_n^{1+\sigma},
                         \ |V_\tau-B|\le C r_n\big)
                       \ge c r_n^\beta.                         \tag{2}
 \end{split}
\]
The row, law, stop and retention event do not depend on \(n\).
The crossing is of the fixed smooth spatial curve \(x=0\), and it
is transverse on \(E\): every retained path is strictly increasing
until \(\tau\), with speed between \(b_-\) and \(b_+\).
The entire retained path up to its stop lies in one fixed phase
compact. In particular all its marks, clocks and stopping positions
are the actual ones.

### Proof

Use the scalar HFP29 law, denoted \((Y,W)\), centered at the origin
at its prescribed focus time \(T>0\). It is continued after \(T\)
with its constant \(\lambda\)-stable row. The proof of HFP29,
as made explicit in HFL29, supplies fixed constants \(K_*,K_0,K_1\)
and times
\[
            T-t_n=K_0 r_n^\sigma
\]
and events \(A_n\in\mathcal F_T\) such that
\[
 \begin{gathered}
 P(A_n)\ge c_0 r_n^\beta,\qquad
 \sup_{0\le s\le T}|W_s|\le K_*,                              \tag{3}\\
 \sup_{t_n\le s\le T}|W_s|\le K_1r_n,\qquad
 \sup_{t_n\le s\le T}|Y_s|\le K_1r_n^{1+\sigma}
                  \quad\hbox{on }A_n.                       \tag{4}
 \end{gathered}
\]
Here \(A_n\) retains only the first \(n\) successful compact stages
and one conditional terminal maximal event. No positive probability
of success through infinitely many stages is assumed. Each finite
successful stage has a uniformly bounded scaled path; the union
of its scaled compact bounds gives the first bound in (3).
The terminal maximal event yields both bounds in (4), with conditional
probability at least \(3/4\). The original stage failure probability
is chosen so its success exponent is less than the prescribed
\(\beta\), as in HFP29.

Choose once and for all \(B>K_*+3\), and make the Galilean change
\[
            X_t=Y_t+B(t-T),\qquad V_t=W_t+B.                 \tag{5}
\]
It changes the original row to
\[
 q_B(t,x,v,w)=q(t,x-B(t-T),v-B,w),
\]
which is again deterministic, increment-even and within the same
fixed bounds. Initially \(X_0=-BT<0\), since \(Y_0=0\).
On \(A_n\), \(X\) is strictly increasing up to \(T\), and
\[
                 |X_T|=|Y_T|\le K_1r_n^{1+\sigma}.          \tag{6}
\]

Put \(b_-=B-K_*-1>0\), take \(b_+=B+K_*+1\), and choose
\(K_2>2K_1/b_-\). Set
\[
                    d_n=K_2 r_n^{1+\sigma}.
\]
The actual constant-row continuation after \(T\) obeys the conditional
stable maximal estimate
\[
 P\!\left(\sup_{T\le s\le T+d_n}|W_s-W_T|>r_n
                    \,\middle|\,\mathcal F_T\right)
      \le C\lambda d_n r_n^{-\sigma}
      = C\lambda K_2r_n.                                   \tag{7}
\]
Let \(B_n\) be the complementary event. For all sufficiently large
\(n\), its conditional probability is at least \(1/2\), independently
of the realized pre-\(T\) history. Therefore
\[
                        P(A_n\cap B_n)\ge(c_0/2)r_n^\beta. \tag{8}
\]

On this intersection the velocity remains in \([b_-,b_+]\) until
\(T+d_n\). If \(X_T\ge0\), the unique first crossing has already
occurred, and
\[
                 T-\tau\le K_1r_n^{1+\sigma}/b_- .
\]
If \(X_T<0\), the true positive-speed continuation crosses before
\(T+d_n\), by (6) and the choice of \(K_2\). Thus in either case
\[
                    |\tau-T|\le C r_n^{1+\sigma}.          \tag{9}
\]
For large \(n\), the interval in (9) is contained in
\([t_n,T+d_n]\), since \(r_n^{1+\sigma}=o(r_n^\sigma)\).
Equations (4) and (7) then give
\[
                         |V_\tau-B|\le(K_1+1)r_n.           \tag{10}
\]
Take any fixed \(H>T\), and enlarge the lower threshold on \(n\)
so \(T+d_n\le H\). On \(A_n\cap B_n\), the event (1) holds.
It is the same \(\mathcal F_\tau\)-measurable event for every \(n\);
it can be implemented as own retention at the bounded stop
\(\tau\wedge H\). Until the retained crossing,
\(-BT\le X_s\le0\), and \(b_-\le V_s\le b_+\), proving the
fixed compact statement. Equations (8)--(10) prove (2).

No jump at \(T\) or at a chosen crossing time is inserted. Position
is its original continuous time integral. The strict speed bounds
hold on the retained paths because of their genuine prehistory,
not because the retained conditional law is assigned a new row.

## 2. The unavailable density exponents

Define the finite genuine crossing submeasure
\[
                  \nu(F)=P(E,\ (\tau,V_\tau)\in F).
\]
The rectangles in (2) have two-dimensional Lebesgue measure at most
\(C r_n^{2+\sigma}\). If \(\nu\) had an \(L^p(dt\,dv)\) density,
then Hölder's inequality would give
\[
       c r_n^\beta\le C_p r_n^{(2+\sigma)(1-1/p)}.
\]
This is impossible whenever
\[
                        1-\frac1p>\frac{\beta}{2+\sigma}.
                                                               \tag{11}
\]
The same conclusion holds for weak \(L^p\), \(1<p<\infty\), by its
standard finite-set integral bound. In particular, if
\(\beta<2+\sigma\), this one crossing submeasure cannot have a
locally bounded density near \((T,B)\). A locally smooth finite
density is therefore also unavailable.

Its time marginal puts at least \(c r_n^\beta\) into an interval
of length \(C r_n^{1+\sigma}\). It cannot have an \(L^p(dt)\) or
weak \(L^p(dt)\) density when
\[
                        1-\frac1p>\frac{\beta}{1+\sigma}.   \tag{12}
\]
Choosing \(\beta<1+\sigma\) excludes a bounded crossing-time
density even though the boundary is constant and the crossing
speed is uniformly bounded above and below.

For every proposed positive small-set exponent independent of
contrast one may first choose a smaller \(\beta\), then fix the
positive lower row bound supplied by HFP29. This does not contradict
a smaller exponent depending on the fixed tuple. Nor does (2)
prove singularity of the crossing law or an atom at its focus.
It excludes precisely the density exponents (11)--(12).

## 3. A positive interval bound survives at each fixed tuple

A useful complementary estimate follows from the genuine forecast
barrier BCP30. Fix any scalar actual law in a fixed tuple, a deterministic
\(L\)-Lipschitz boundary \(\gamma\), and a genuine crossing time
\(\tau\) satisfying \(X_\tau=\gamma(\tau)\). Retain any event \(E_M\)
on which the velocity is bounded by \(M\) up to that stop. On a
buffered strip \(\tau\in[t_*,H]\), where \(t_*>0\), there are
structural \(\kappa>0\) and \(C=C(t_*,H,M,L)\) such that
\[
 P(E_M,\ \tau\in[a,a+\delta])
                         \le C\delta^\kappa                 \tag{13}
\]
for \(a\ge t_*\) and \(0<\delta\le1\).

Indeed the event in (13) implies
\[
                  |X_a-\gamma(a)|\le(M+L)\delta,
\]
by the actual flight between \(a\) and \(\tau\). BCP30 (5), applied
at deterministic time \(a\) from time \(a-t_*/2\), has its forecast
scale uniformly bounded below. Its initial forecast factor is at
most one. It therefore bounds the probability of this spatial
interval by \(C\delta^\kappa\). If \(M+L=0\), the event is contained
in the exact spatial level set and has probability zero by the
same barrier limit. No density or Markov property is used in (13).

Thus bounded-speed crossing-time laws have no atoms at interior
deterministic times and satisfy a positive interval Frostman bound.
This interval estimate does not control arbitrary Borel sets by
their Lebesgue measure: a singular measure can satisfy it. In
particular it does not permit charging an arbitrary small bad-time
set from the native fiber deficit.

## 4. Consequence for the native curve route

NLC31 provides deterministic Lipschitz native spatial curves with
\[
 \int_0^H\!\int r(v)|b_\alpha(t,x_i(t),v)-i|\,dv\,dt
                                                     \le C_H\alpha.
\]
A proposed crossing argument that pairs one genuine color with
the other curve must pay this Lebesgue time–velocity deficit under
its **actual** crossing measure. A universal bounded crossing flux,
even on compact transverse histories, cannot justify that payment:
(2) supplies a permitted counterexample to that exact interface.

A tuple-dependent \(L^p\) estimate with \(p>1\), a uniform-integrability
modulus of crossing flux, or an inequality using the same native
field and its paid source remains open. Even an \(L^p\) bound alone
typically changes an \(O(\alpha)\) integral into
\(O(\alpha^{1-1/p})\), which is too large for the first-order sharp
logarithmic comparison unless another mechanism supplies the
lost power. Nothing here constructs two opposite-color native
curves for the focusing law, or refutes the exact classical target.

