# Independent audit of HAO30

**18 November 2026. Source audited:** \`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`,
\`notes/root_homogeneous_angular_kernel_occupation_estimate.md\`.

**Verdict: NO_GAP_FOUND in the stated restricted-class occupation theorem.**
The row must be homogeneous in the jump radius. The theorem does not
assert the unrestricted repository target or supply the separate local
hitting and exterior-tail steps of a Hölder proof.

I reconstructed the native entropy inequality, perspective bridge, copy
coefficient, covariance order, horizon/age integration, and density limit.
This audit also makes the infinite-cascade convergence estimates explicit.

## 1. Native comparable-density inequality and uniformity at gamma one

Write \(h=\gamma-1\in(0,1/2]\). If \(u/v\ge2\Lambda/\lambda\),
then
\[
 Au-Bv\ge\lambda u-\Lambda v
       \ge(\lambda/2)u\ge(\lambda/2)(u-v).
\]
The reversed case is identical after interchanging the endpoints.
Thus no row debit is needed outside the comparable-density region.

On that region, the divided difference of \(x^h\) is
\(h\int_0^1(tu+(1-t)v)^{\gamma-2}dt\).
The decomposition
\[
 Au-Bv=\tfrac12(A+B)(u-v)+\tfrac12(u+v)(A-B)
\]
and Young's inequality give precisely a positive multiple of the stable
entropy square and a remainder bounded by
\(C h\min(u,v)^\gamma(A-B)^2\).
The comparison constant is uniform as \(h\downarrow0\).

Symmetric integration has the asserted sign for the weak forward
operator \(L_\sigma(Ap)\). For the angular case the same calculation is
performed on each fixed direction; the common lower bound produces
the full isotropic stable energy. Increment evenness is sufficient.
No source-receiver symmetry of the row is used.

## 2. The perspective and its global endpoint estimate

For \(V(p,q)=p^{\gamma-2}q^2\), its Hessian is nonnegative for
\(1<\gamma<2\). At endpoints \((u,Au),(v,Bv)\), dividing the Bregman
divergence by \(u^\gamma B^2\) gives
\[
 r^2-(2r+\gamma-2)t^{\gamma-1}
                  +(\gamma-1)t^\gamma,\qquad
 t=v/u,\quad r=A/B .
\]
The positive stationary point is
\(t=(2r+\gamma-2)/\gamma\). If it does not exist, the infimum is
the limit at zero. Hence the source's exact formula (5) is correct.

The quadratic coefficient at \(r=1\) is
\((2-\gamma)/\gamma>0\). At \(\gamma=1\), the limiting expression is
\(r^2-(2r-1)_+\), which equals \((r-1)^2\) for \(r\ge1/2\)
and \(r^2\) otherwise. Since the allowed ratio interval is compact
inside \((0,\infty)\), the lower bound by \(c(r-1)^2\) is uniform
on the entire stated gamma interval.

Jensen's exact Bregman identity gives (6). In the bridge identity,
the estimate for the first endpoint uses
\(\min(p(x),p(x'))^\gamma\le p(x)^\gamma\), and then
\(\int G_u(y-x')dx'=1\). The second endpoint is symmetric.
This proves (7) without a likelihood-ratio estimate. Subordination
covers every positive radial scale. For an angular row it is essential
that the coefficient feature \(A_\omega\) is fixed through that entire
one-dimensional scale integral.

## 3. The actual Gaussian-copy coefficient

The density-gradient perspective
\(p^{\gamma-2}|b|^2\) is jointly convex in the stated range, so the
quadratic Fisher quantity contracts under commuting Gaussian convolution.
Convexity of \(\int f^\gamma\) gives
\[
 I_{\sigma,D}(f)\ge c_\sigma
 \int_0^\infty u^{-1-\sigma/2}
       [E_\gamma(f)-E_\gamma(P_u^D f)]\,du .
\]
There is no division by \(\gamma-1\) in this step. Fisher monotonicity gives
\[
 E_\gamma(f)-E_\gamma(P_u^D f)
 \ge \min(u,t)I_{2,D}(P_t^D f).
\]
The exact radial integral is a structural positive multiple of
\(t^{1-\sigma/2}\), proving (9) uniformly as \(\gamma\downarrow1\).

For \(a=2/\sigma\),
\[
 D_r^\mathsf T\Gamma_r^{-1}D_r
       =2(a+1)r^{-a}I_d .
\]
For example \(t=\theta r^a/[8(a+1)]\) ensures
\[
 \theta\Gamma_r
   =\tfrac12\theta\Gamma_r+tD_rD_r^\mathsf T+R_r,
 \qquad R_r\succeq0 .
\]
Apply (9) to the half-amplitude density and then contract Fisher under
the remainder. The coefficient is
\[
 \theta r^{a-1}(\theta r^a)^{\sigma/2-1}
       =\theta^{\sigma/2},
\]
because \(a\sigma/2=1\). Thus (10) has exactly the claimed age and
amplitude powers. It is a comparison between different amplitudes;
no false same-amplitude Bernstein estimate is invoked.

Along \(r=S-t\), the mean \(M_rZ_t\) has its free-transport derivative
cancelled. The covariance derivative is
\(-\theta r^{a-1}D_rD_r^\mathsf T\). Its contribution to
\(d_t\int p^\gamma\) is therefore the POSITIVE
\(\theta r^{a-1}I_{2,D_r}(p)\) in (11).

## 4. Infinite-cascade convergence and absorption

The recurrence
\[
 w_{n+1}=(4C_{\rm copy}/\lambda)
                \theta_n^{\sigma/2}w_n
\]
makes the \(n\)-th copy at most
\((\lambda/4)w_{n+1}I_{\sigma,D_r}(p^{\theta_{n+1}})\).
The next level has the negative coefficient \(\lambda/2\), leaving
a nonnegative amount of dissipation after all copies are absorbed.

Here is an explicit justification for passage through the infinite sum.
On a compact positive-age strip \(\epsilon\le r\le T\),
\[
 \|p^\theta\|_\infty\le C_{\epsilon,T}\theta^{-d},\qquad
 \|L_{\sigma,D_r}G_{\theta\Gamma_r}\|_1
       \le C_{\epsilon,T}\theta^{-\sigma/2}.
\]
The convolved coefficient measures have total mass at most \(\Lambda\).
Consequently the absolute native derivative of \(E_\gamma\) is bounded
by a fixed polynomial in \(\theta^{-1}\), uniformly in physical time
and \(1<\gamma\le3/2\). The Gaussian Fisher inequality obtained by
conditional Cauchy–Schwarz bounds the copy by another such polynomial.

The perspective debit is finite with the same type of bound. Its
Gaussian entropy difference is bounded both by
\(\Lambda^2 E_\gamma(p^\theta)\) and by Gaussian time times its
quadratic perspective production. The latter is bounded by
\(C\|p^\theta\|_\infty^{\gamma-1}\) times the Gaussian Fisher scale:
differentiate the Gaussian convolutions, use \(q/p\in[\lambda,\Lambda]\),
and apply conditional Cauchy–Schwarz. Integrating the minimum of these
two bounds against \(u^{-1-\sigma/2}du\) gives polynomial growth in
\(\theta^{-1}\).

The weights
\[
 w_n=(B\theta_0^{\sigma/2})^n
                       2^{-\sigma n(n-1)/4}
\]
dominate every such fixed exponential growth in \(n\).
Thus the energies, native derivatives, copies, and debits converge
absolutely in the integrated positive-age identity. One can first
sum finitely, including the terminal positive copy, and then pass to
the limit. That terminal contribution tends to zero by the same
bounds. No unresolved last-amplitude copy is discarded.

## 5. Covariance order and direction of the debit comparison

In free-flight coordinates,
\[
 \Sigma_r=r^a
 \begin{pmatrix}
 2r^2/[a(a+1)(a+2)]&-r/[a(a+1)]\\
 -r/[a(a+1)]&1/a
 \end{pmatrix}\otimes I_d .
\]
After the positive scaling by
\(r^{a-1}\operatorname{diag}(rI,I)\), its derivative corresponds to
\[
 \begin{pmatrix}
 2/[a(a+1)]&-1/a\\
 -1/a&1
 \end{pmatrix}\otimes I_d .
\]
The determinant of each two-by-two block is
\((a-1)/[a^2(a+1)]>0\). Therefore a structural \(c_a>0\) exists with
\(r\Sigma'_r\succeq c_a\Sigma_r\). Differentiating
\(r^{-c_a}\Sigma_r\) gives (14).

The physical ray becomes \(e=(0,\omega)\) in these coordinates.
Its leverage is
\(e^\mathsf T\Sigma_r^{-1}e=2(a+1)r^{-a}\), uniformly on the sphere.
Thus, for a suitable structural change of variable from the ray
Gaussian time \(s\) to \(u\),
\[
 \theta\Sigma_r+s ee^\mathsf T
                 \preceq(1+u)\theta\Sigma_r .
\]
The perspective decreases when a positive Gaussian covariance is added.
It follows that the ray entropy gap is at most the full covariance
gap in (15), with the stated direction. The substitution contributes
\(\theta^{-\sigma/2}r^{-a\sigma/2}
=\theta^{-\sigma/2}/r\).

Next \(\Sigma_{L(u)r}\succeq(1+u)\Sigma_r\), so the full covariance
gap is at most
\(V(\theta\Sigma_r)-V(\theta\Sigma_{L(u)r})\).
Both comparisons are upper bounds, as needed.

## 6. The age telescope lands on the identical fine face

At fixed physical time and fixed angular direction, the pair of native
measures is fixed. Only its Gaussian covariance varies with age.
For the decreasing nonnegative function
\(v(r)=V_{t,\omega}(\theta\Sigma_r)\),
\[
 \int_\epsilon^R[v(r)-v(Lr)]\,\frac{dr}{r}
 \le(\log L)v(\epsilon).
\]
This holds also when \(L\epsilon>R\); the difference of the two
logarithmic integrals has the same identity, and the upper endpoint
term is nonnegative. The integral
\(\int_0^\infty u^{-1-\sigma/2}\log(1+u)\,du\) is finite at both ends.
Tonelli is legitimate because all its integrands are nonnegative.
Finally \(V(p,q)\le\Lambda^2p^\gamma\), giving (16).

The terminal-horizon integration has exact fine face
\[
 \int_0^{T-\epsilon}\sum_n w_n
     E_\gamma(\mu_t*G_{\theta_n\Sigma_\epsilon})\,dt .
\]
The debit bound at the SAME physical time ends at
\(\mu_t*G_{\theta_n\Sigma_\epsilon}\), not at another law, age,
or transported initial measure. This identity is what makes (17)
an absorbable estimate.

## 7. Absorption uniform near one and the density conclusion

In phase dimension \(2d\), pointwise Gaussian domination gives
\[
 G_{\theta_n\Sigma_\epsilon}
       \le2^{nd}G_{\theta_0\Sigma_\epsilon}.
\]
Hence the debit sum is bounded by
\[
 \left(\sum_n w_n\theta_n^{-\sigma/2}2^{nd\gamma}\right)
          E_\gamma(\mu_t*G_{\theta_0\Sigma_\epsilon}).
\]
The parenthesized constant is uniform on \(1<\gamma\le3/2\), by the
super-exponential decay of \(w_n\). Since \(w_0=1\), it multiplies
a term already included in the fine face. All earlier constants were
uniform near one, so choosing \(\gamma-1\) sufficiently small absorbs
the debit.

The initial probability law need not have moments or a density.
Its Gaussian maximum and mass one imply
\[
 E_\gamma(\mu_0*G_{\theta_n\Sigma_S})
 \le C\theta_n^{-d(\gamma-1)}S^{-D(\gamma-1)}.
\]
The weighted sum is finite, and \(D(\gamma-1)<1\) makes its age
integral finite at zero. This proves the stated power of \(T\).

The single \(\theta_0\) fine-face term supplies a uniform
\(L^\gamma(dt\,dz)\) bound. Its covariance tends to zero.
Testing compact continuous functions, applying Holder, and passing
to the approximate-identity limit proves absolute continuity of
\(dt\,\mu_t\), with the claimed bound. Disintegration asserts phase
densities for almost every physical time, as the statement requires.

## 8. Scope retained

The proof is valid for the original radius-homogeneous angular
coefficient measures, including predictable history dependence and
without martingale uniqueness. It retains every stable mark and
uses no phase regularity of the coefficients.

For arbitrary radius-dependent rows, the fixed feature in the
subordination and age telescope changes with radial scale. The
present proof does not identify those features, and the theorem
must not be extended to that class. It also does not itself prove
the requested local Hölder estimate.
