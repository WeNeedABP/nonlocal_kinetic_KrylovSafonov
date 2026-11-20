# Full-phase native history risk under the actual Gaussian clock weight

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: auxiliary theorem with explicit original-law premises. It pays the
immutable original-colour history term. It does not pay the complete
Gaussian copy or identify a new kinetic lower face.

## 1. Sources and the exact improvement

Two sources were read in full:

* BGR27 v2,
  `research/2026-11-17-morning-continuation/notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c`, especially BGR25--26.
  It proves the full-phase classifier/layer-cake budget on the ORIGINAL
  stopped cohort from that cohort's sharp field and its own \(O(\alpha)\)
  fidelity. It explicitly does not import a natural-law spatial decoder.
* `challenge_binary_remaining_risk_stein_current.md`,
  blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d`, especially B3, B8,
  and B13. Its independent audit is blob
  `53400614f997e02077345d2c1865ba01c995e95c`.
  Its exact Gaussian current weight is
  \(\min(1,qs\ell(s))/s\), multiplying remaining binary risk times one
  logarithm.

The new calculation uses the FULL PHASE observer, undoes its invertible
forecast shear, and normalizes that actual mark weight. The resulting
finite probability measure has polynomial noise moments. This is enough
for BGR's logarithmic-width classifier argument, even though the Gaussian
future covariance is random and can be arbitrarily small.

No Student kernel is added. Thus changing the copy amplitude does not
silently change a second, non-Gaussian observation kernel. The radial
coefficient label remains attached to its original \(q\) throughout;
the change of variable below is only for estimating a positive integral.

## 2. Clock, observation, and original-law hypotheses

Fix \(d\geq1\), \(0<\sigma<2\), and put
\[
 a=\sigma/2\in(0,1),\quad
 D_r=\binom{rI}{I},\quad M_r(x,v)=(x+rv,v).
\]
The common scalar stable clock has Lévy measure
\[
                     \nu(dq)=c_a q^{-1-a}\,dq.               \tag{H1}
\]
All clock constants below are structural. Future clock increments are
independent of the original incoming past; the current mark \(q\) is
the actual inserted Palm mark. At a fixed physical time \(t\), lag \(r>0\),
and current bridge fraction \(s\in(0,1]\), define
\[
 \Gamma_r=\int_0^rD_{r-u}D_{r-u}^{T}\,dS_{t+u},\qquad
 S_{\vartheta,q,s}
  =\vartheta[\Gamma_r+q(1-s)D_rD_r^T],\quad \vartheta>0.        \tag{H2}
\]
Gaussians indexed by a matrix \(C\) have covariance \(2C\).
For an original incoming phase point \(Z=(X,V)\), the observation is
\[
 O=M_rZ+D_rW_{q,s}+G_{S_{\vartheta,q,s}}.                       \tag{H3}
\]
The current increment has the actual even bounded Gaussian tilt of the
source row: conditionally on its incoming history,
\(W_{q,s}\) has density bounded above and below by structural multiples
of a Gaussian with variance comparable to \(qs\).
This is precisely the bridge class in B1 of the current source.
The original incoming history may be reweighted by the actual mark rate,
which lies between structural positive constants. We retain that
reweighting. In particular, the proof does not replace a source-dependent
row by its unweighted conditional mean.

Let \(I\in\{0,1\}\) be the immutable original colour, carried by the SAME
incoming history. Let \(d\Omega(t,\zeta)\) be the declared finite original
birth/time weight; the notation \(\zeta\) includes any fixed birth
parameters. The original alive incoming measures have total weighted
mass at most \(\overline M<\infty\). Killing has already occurred before
the current mark, and the entire current bridge in (H3) is retained.

The following native premises are exactly those needed from BGR25--26.

1. On the original compact box containing each alive incoming phase
   point there is a clipped field \(w_{\alpha,j}\in[0,1]\) whose fixed
   native limit has sharp same-time modulus
   \[
      |w_\alpha(t,z)-w_\alpha(t,z')|
                \leq \rho_0(z-z')^\alpha,\qquad
      \rho_0(x,v)=|v|+|x|^{1/(1+\sigma)}.                     \tag{H4}
   \]
   Fixed-box classical errors vanish as \(j\to\infty\).
2. On this SAME original stopped law,
   \[
    \int {\mathbb E}_{\rm alive}
       |w_{\alpha,j}(t,Z_{t-})-I|\,d\Omega
                       \leq C_{\rm fid}\alpha+e_j.           \tag{H5}
   \]
3. At each fixed \(\alpha\), all lags, amplitudes, boxes, and finite
   positive floors used below are fixed BEFORE \(j\to\infty\).
   Their errors are removed before any outer \(\alpha\)-limit.

The constants may depend on the declared finite original time/birth
weight. No timewise normalization by surviving mass is made.

For the two observed colour densities \(p_0,p_1\), write
\[
 p=p_0+p_1,\quad b=p_1/p,\quad
 R=\int p\,b(1-b),\quad R_2=\int p[b(1-b)]^2.                  \tag{H6}
\]
These are homogeneous finite-measure quantities. In particular
\(0\leq R_2\leq R\), and \(R\) is bounded by the error of any classifier
of \(I\) based on the observation.

## 3. Full-phase future Gramian: all inverse moments

Undoing the forecast shear gives
\[
 M_r^{-1}D_r=E_v=\binom0I,\qquad
 \Sigma_r=M_r^{-1}\Gamma_rM_r^{-T}
          =\int_0^r\binom{-uI}{I}(-uI,I)\,dS_{t+u}.           \tag{H7}
\]
Set
\[
 A_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I).
\]
Stable-clock scaling gives
\[
          A_r^{-1}\Sigma_rA_r^{-T}\ \stackrel{\rm law}=\ \widehat\Sigma,
 \qquad
 \widehat\Sigma=\int_0^1\binom{-uI}{I}(-uI,I)\,dS_u.           \tag{H8}
\]

The matrix \(\widehat\Sigma\) is positive definite almost surely, and
\[
 {\mathbb E}\|\widehat\Sigma^{-1}\|^m<\infty
       \quad\hbox{for every }m>0,\qquad
 {\mathbb E}(\operatorname{tr}\widehat\Sigma)^b<\infty
       \quad\hbox{for every }0<b<a.                          \tag{H9}
\]
Here is a direct proof of the inverse assertion. Choose two disjoint
closed subintervals \(I_1,I_2\subset(0,1)\), separated by a fixed
positive distance. There is a structural \(c>0\) such that for every
\((\xi,\eta)\in\mathbb R^{2d}\) and every \(u_i\in I_i\),
\[
 |-\!u_1\xi+\eta|^2+|-\!u_2\xi+\eta|^2
                         \geq c(|\xi|^2+|\eta|^2).
\]
Average this inequality against the normalized clock measures on the
two intervals. If \(Z_i=S(I_i)\), it follows that
\[
             \widehat\Sigma\geq c\min(Z_1,Z_2)I.
\]
Each \(Z_i\) is a positive stable variable. Its Laplace transform is
\(\exp(-c_i\lambda^a)\), so Mellin's formula gives, for \(m>0\),
\[
 {\mathbb E}Z_i^{-m}
 =\frac1{\Gamma(m)}\int_0^\infty
       \lambda^{m-1}e^{-c_i\lambda^a}\,d\lambda<\infty.
\]
The positive-moment assertion follows from
\(\operatorname{tr}\widehat\Sigma\leq C S_1\).
Products of a fixed positive inverse moment and any positive moment
strictly below \(a\) are finite by Hölder, taking its exponent sufficiently
close to one on the positive clock moment.

Define the dimensionless leverage
\[
 L=\|E_v^T\widehat\Sigma^{-1}E_v\|,\qquad
 \ell_*=\|D_r^T(\vartheta\Gamma_r)^{-1}D_r\|
                 =\frac{L}{\vartheta r^{2/\sigma}}.          \tag{H10}
\]
Thus \(0<{\mathbb E}L^a<\infty\), and all positive moments of \(L\) are
finite. The future clock in this formula remains part of the original
conditioning data, not a newly chosen clock for each colour.

## 4. Exact finite normalization of the actual current weight

The precise current weight is
\[
 k(q,s)=\frac{\min(1,qs\ell(s))}{s},\qquad
 \ell(s)=\|D_r^TS_{\vartheta,q,s}^{-1}D_r\|.
\]
Positivity of the remaining-current covariance gives the pointwise bound
\[
             k(q,s)\leq k_*(q,s)
                     :=\frac{\min(1,qs\ell_*)}{s}.           \tag{H11}
\]
No receiving mark is discarded.

Make the scalar substitution
\[
                q=\frac{\vartheta r^{2/\sigma}}{L}\,w .
\]
Then the COMPLETE measure transforms as
\[
 \nu(dq)\,k_*(q,s)\,ds
 =c_a\vartheta^{-a}r^{-1}L^a
       w^{-1-a}\min(1,ws)\,dw\,\frac{ds}{s}.                  \tag{H12}
\]
The dimensionless \((w,s)\)-measure is finite:
\[
 \int_0^\infty\int_0^1
 w^{-1-a}\min(1,ws)\,\frac{ds}{s}\,dw
                         =\frac1{a^2(1-a)}.                 \tag{H13}
\]
Indeed its \(s\)-integral is \(w\) for \(w\leq1\), and
\(1+\log w\) for \(w>1\). Its \(w^{p/2}\)-moment is finite for every
\(0<p<\sigma\).

Let \(\Pi\) be the probability measure obtained by normalizing
\(L^a\) times the future-clock law and the finite measure in (H13).
It is independent of \(r,\vartheta\), and of the original incoming past.
The current Gaussian tilt and original mark-rate reweighting are still
evaluated at the ORIGINAL \(q=\vartheta r^{2/\sigma}w/L\); they have
not been turned into functions of \(w\) with the radial label frozen.
Their structural upper bounds suffice for the estimates below.

In particular, the unnormalized weight in (H12) has order
\(\vartheta^{-a}r^{-1}\). This is the critical inverse-lag factor,
now with its exact finite probability carrier displayed.

## 5. Noise moments on that same normalized carrier

Under \(M_r^{-1}\), the observation (H3) is the original incoming
\(Z\) plus noise
\[
 N=E_vW_{q,s}
       +G_{\vartheta[\Sigma_r+q(1-s)E_vE_v^T]}.               \tag{H14}
\]
There is no original-velocity forecast error in this formula:
the original \(X\) coordinate is recovered exactly before the added
noise is applied.

For \(0<p<\sigma\), the complete normalized carrier satisfies
\[
 {\mathbb E}_{\Pi,\rm current,Gaussian}
        [\rho_0(N)^p]
 \leq C_p\,r^{p/\sigma}
                (1+\vartheta)^p.               \tag{H15}
\]
Constants include only the structural bounded-tilt constants and fixed
dimension/order parameters. The proof is explicit:

* after scaling by \(A_r^{-1}\), the current increment has variance
  comparable to \(\vartheta ws/L\);
* its remaining-current Gaussian copy has variance
  \(\vartheta^2w(1-s)/L\);
* the future Gaussian copy has covariance \(2\vartheta\widehat\Sigma\).

The first two terms use the \(w^{p/2}\)-moment of (H13) and
\({\mathbb E}L^{a-p/2}<\infty\). The last uses
\({\mathbb E}[L^a(\operatorname{tr}\widehat\Sigma)^{p/2}]<\infty\),
which follows from (H9) because \(p/2<a\).
For the position component of \(\rho_0\), the required Gaussian moment
is the smaller exponent \(p/(1+\sigma)\), so the same argument applies.
Both \(\vartheta^{1/2}\), \(\vartheta\), and their powers
\(1/(1+\sigma)\) are bounded by a structural multiple of
\(1+\vartheta\); this is why (H15) holds also when \(\vartheta<1\).
Finally \(\rho_0(A_rz)=r^{1/\sigma}\rho_0(z)\).
This proves (H15) without any moment assumption on the original phase
point or incoming velocity.

An additional positive Gaussian floor is allowed at a finite lag floor
provided its scaled \(p\)-moment is retained. For a fixed finite list
of lags it can be sent to zero after the other parameters are fixed.
It cannot be left fixed while claiming a uniform estimate down to
\(r=0\).

## 6. Native classifier and logarithmic-width budget

Put \(r=e^{-\sigma z}\). Choose fixed \(b_0>0\) sufficiently small and
\(c_f>0\) so that \(4b_0<1\) and \(2b_0c_f\leq1/2\).
For \(z\geq z_0\), \(\alpha z\leq c_f\), use the two level sets
\[
 w_\alpha(t,\cdot)\leq b_0\alpha z,\qquad
 w_\alpha(t,\cdot)\geq1-b_0\alpha z,
\]
intersected with the ORIGINAL compact box. By (H4) their mutual
\(\rho_0\)-distance is at least
\[
 (1-2b_0\alpha z)^{1/\alpha}
                 \geq e^{-4b_0z}=e^{-\gamma z},
       \qquad \gamma=4b_0<1.                                \tag{H16}
\]
At fixed \(\alpha\) and a fixed finite \(z\)-interval the classical
errors can first be removed, exactly as in BGR26.

Use the nearest-set classifier after undoing \(M_r\).
If the true incoming point is in its colour's level set and
\(\rho_0(N)<\tfrac12e^{-\gamma z}\), classification is correct.
If one of the level sets is empty, the same statement holds by assigning
the available colour; if both are empty, the original field error pays
the entire incoming mass. Therefore the normalized observed Brier risks
are bounded by
\[
 C\int{\mathbb P}_{\rm alive}
       (|w_{\alpha,j}-I|>b_0\alpha z)\,d\Omega
 +C\overline M\min\!\left\{1,
       (1+\vartheta)^p
                  e^{-p(1-\gamma)z}\right\}.                \tag{H17}
\]
The bounded original mark-rate reweighting only changes \(C\).
The random future leverage has already been included in \(\Pi\).

Integrate \(z\) BEFORE using (H5). Ordinary nonnegative layer cake gives
\[
 \int_{z_0}^{Z}\int{\mathbb P}_{\rm alive}
       (|w_{\alpha,j}-I|>b_0\alpha z)\,d\Omega\,dz
      \leq \frac{C_{\rm fid}\alpha+e_j}{b_0\alpha}.
\]
The second term of (H17) has integral at most
\(C_p\overline M[1+\log(1+\vartheta)]\).
Consequently, for \(z_0\leq Z\leq c_f/\alpha\),
\[
 \int_{z_0}^{Z}
       {\cal R}_{\vartheta,\alpha,j}(z)\,dz
 \leq C\left[
      C_{\rm fid}+e_j/\alpha+
      \overline M(1+\log(1+\vartheta))\right].
                                                               \tag{H18}
\]
Here \({\cal R}\) denotes either \(R\) or \(R_2\), averaged over the
EXACT normalized carrier \(\Pi\), actual incoming histories, and
\(d\Omega\). No natural-law spatial decoder is used.

The native order is essential: for each fixed \(\alpha\), finite \(Z\),
and finite amplitude list, first take \(j\to\infty\), remove the declared
box/floor errors, and only then let \(\alpha\) decrease. In particular
\(e_j/\alpha\) is removed at fixed \(\alpha\); it is not asserted small
under an arbitrary simultaneous sequence.

## 7. Payment of the actual risk-log current

Let \(M(t,q)\) be the actual incoming mass for one mark. It is bounded
by a structural multiple of the original incoming mass. The function
\(x\mapsto x\log(eM/x)\) is increasing on \(0\leq x\leq M\) and concave.
Apply its perspective Jensen inequality to the finite normalized
history carrier and then in \(z\). Combining (H12) and (H18) gives
\[
\begin{split}
 &\int_{e^{-\sigma Z}}^{e^{-\sigma z_0}}
   \int d\Omega\,
   {\mathbb E}_{\rm future}
   \int_0^\infty\nu(dq)\int_0^1
       k(q,s) R_2(q,s)
                 \log\!\frac{eM(t,q)}{R_2(q,s)}\,ds\,dr \\
 &\qquad\leq
 C\vartheta^{-a}
 \left[C_{\rm fid}+e_j/\alpha+
       \overline M(1+\log(1+\vartheta))\right]
                         \log(e+Z).                         \tag{H19}
\end{split}
\]
Zero risks are assigned their continuous zero value.
The same bound holds with \(R\) in place of \(R_2\).

The exact single-bridge Brier current estimate B13 in the source has
coefficient \(C/\vartheta\) in front of this risk-log integral.
Its resulting history debit is therefore
\[
 C\vartheta^{-1-a}
 [C_{\rm fid}+e_j/\alpha+
   \overline M(1+\log(1+\vartheta))]
                                     \log(e+Z).              \tag{H20}
\]
No amplitude-dependent constant from a fraction integral has been
hidden: (H11)--(H13) were used directly.

For increasing dyadic amplitudes
\(\vartheta_j=2^j\vartheta_0\), with fixed \(\vartheta_0\geq1\),
\[
 \sum_{j=0}^{N-1}
  \vartheta_j^{-1-a}(1+\log\vartheta_j)
 \leq C_a\vartheta_0^{-1-a}(1+\log\vartheta_0).                 \tag{H21}
\]
Thus this IMMUTABLE-COLOUR history term is \(O(\log(e+Z))\), uniformly in
the number of amplitudes. This does not make the complete copy cost
sublinear: its exact current and faces have other terms.

## 8. What is and is not transferred

The theorem pays the original immutable bit's Gaussian history current
under the actual full radial measure. It is useful because the critical
\(1/r\) measure now carries the native full-phase logarithmic-width
classifier budget rather than a constant mass.

For coherent terminal square-root features, one still must replace
their squared populations by these original-colour populations on
THIS same random-leverage carrier. A physical-time total variation
estimate alone does not accomplish this. A separate delayed-time
martingale/clock-weight argument is being developed by the root
workstream; no unproved version of that argument is used above.

Likewise, summing Gaussian amplitude inequalities requires one fixed
prior and finite amplitude-independent averaging measure, or a proved
replacement estimate. Formula (H12) does not justify treating the
original coefficient label \(q\mapsto k(t,z,\cdot)\) as unchanged
after rescaling \(q\). It estimates a positive integral only.

Finally, an exact original-current comparison is still needed to absorb
the full Gaussian copy. The auxiliary balanced-atom calculation in
`duality_increasing_amplitude_face_and_copy_balance.md`,
blob `5290ce9abd85b73f285e7d89ee61e7b30f3af515`,
shows why the copy can be of order \(N\) on the same rectangles whose
faces are of order \(N\). H19--21 do not contradict that calculation
and are not a target resolution.
