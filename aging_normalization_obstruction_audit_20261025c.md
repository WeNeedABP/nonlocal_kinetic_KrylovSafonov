# Independent audit of the scalar aging-normalization obstruction

Date: 2026-10-25. Auditor: /root/phase_selection/audit_pas/audit_cantor.
Verdict: **NO GAP FOUND in the stated scalar-normalization obstruction.**
The finite-generator limit at a fixed noncollinear configuration is
valid, and the differential inequality rules out every positive
\(C^1\) scalar normalization satisfying both stated requirements.
No state-dependent correction or target theorem is ruled out.

## 1. Frozen provenance and scope

| Source | SHA256 | Git blob |
|---|---|---|
| aging_normalization_obstruction_20261025c.md (ANO) | d6ea46058d3c7db69b8ea7055e7fd2d25357383817687ff72d6caefff8060207 | ccd0e7685adfd452356aded6345d7c266001a358 |
| global_phase_area_barrier_20261025b.md (GPA) | 8426260996b47946496c6f59ddef1b44bee1867514f90d411f6a0bfd7f864cd9 | 1aaa2706ac10b9120878b42fcd16ebc6d07c99fb |
| phase_area_supermartingale_20261025c.md (PSM) | b69c5b5a178094b77d98f7cabd11da06e8b9a1c1de86fdfe234c0e2ec655bb78 | 1bf4b3e110c9c44a5d50c37ec4971c46b7db6634 |
| quantile_regularization_budget_20261025c.md (QRB) | 10bd76795b0df48e5de1fa507f37fb016a02a391111edbe60fe73f1fd0b85d45 | 1dbfe0c690c0d0c986fb46baa12fb41514dadc51 |

All four sources were read completely and their local hashes checked.
The actual constant model also uses
linear_tail_all_dimensions_20261025b.md, previously fetched and read
in this audit session from repository
lukasniebel/nonlocal_kinetic_KrylovSafonov at pinned commit
d6bad21a0c0023af9102b8f5b9270936961c94df, returned blob
cf326d07f7142ba1774f7650de70aa2f9098cf60.
The new finite-generator and scalar-normalization arguments were
reconstructed independently. No source or shared-index file was edited.

The claim concerns \(d=1\), \(0<\sigma<2\), integer \(\beta\ge2\),
and a fixed sufficiently large population obeying GPA's condition.
It requires a pointwise sign for every configuration, and a uniform
bound including coincident configurations as the increasing age
approaches zero. The scaling factor \(b(h)\) depends only on age,
is positive, and is \(C^1\) on its positive-age interval.
It may depend on fixed structural parameters, but not on the state.

## 2. The Gram matrix and its derivative

Let \(a=2/\sigma>1\). Direct differentiation of the stated matrix gives
\[
 C_h'=\kappa
 \begin{pmatrix}
 2h^{a+1}/[a(a+1)]&-h^a/a\\
 -h^a/a&h^{a-1}
 \end{pmatrix},
 \qquad
 \det C_h'=
 \frac{\kappa^2(a-1)h^{2a}}{a^2(a+1)}>0.
\]
Its diagonal entries are positive, so \(C_h'\) is positive definite.
In particular \(C_h\downarrow0\) in positive order as \(h\downarrow0\).
Also
\[
 \det C_h=
 \frac{\kappa^2h^{2a+2}}{a(a+1)^2(a+2)}.
\]
Both formulas agree with GPA/PSM. The restriction \(\sigma<2\)
supplies \(a>1\) and \(C_h'\to0\).

For \(F_h(S)=\det(S+C_h)^{-\beta/2}\),
\[
 \partial_h\log F_h
    =-\frac\beta2\operatorname{tr}[(S+C_h)^{-1}C_h']\le0.
\]
GPA's inequality for \(G-\partial_h\), together with this sign,
implies the favorable inequality for \(G+\partial_h\) as well:
\[
 (G+\partial_h)F_h
       =(G-\partial_h)F_h+2\partial_hF_h\le0.
\]
Thus the unnormalized increasing-age test is indeed favorable.
The objection concerns what happens after scalar multiplication,
not a failure of this underlying sign.

## 3. The constant joint law and the receiving singularity

Take equal constant tail slopes in the LTA construction. Conditional
on a common scale \(q\), the raw Gaussian marks are independent
with the same variance. Integrating their joint Gaussian law against
\(q^{-1-\sigma/2}dq\) gives an isotropic stable vector. Orthogonal
centering preserves isotropy on the centered subspace
\(\mathcal H\), of dimension \(m=N-1\).
The jump density there is \(c|w|^{-m-\sigma}\).
This is an actual constant admissible own-coordinate model, although
the raw coordinates share the clock and are not unconditionally
independent.

Fix centered \(X,V\) with \(A=|X|^2>0\) and
\(Q_XV\ne0\), where \(Q_X\) projects onto the complement of \(X\)
inside \(\mathcal H\). This complement has dimension \(n=N-2\).
At frozen \(X\),
\[
 \Delta=A|Q_XV|^2,\qquad
 U(X,V)=A^{-\beta/2}|Q_XV|^{-\beta}.
\]
The affine receiving singularity in the jump variable is
\(Q_Xw=-Q_XV\), a line of codimension \(n\).
The population condition gives
\(n\ge2(\beta+2)\) for equal slopes, hence \(\beta<n\).
That strict inequality is exactly the local-integrability threshold
at this receiving line.

## 4. Complete domination for \(L F_h\to L U\)

The convergence of the generator requires more than pointwise
convergence of \(F_h\). The following verifies both its source and
receiving parts.

Choose \(\delta>0\) small enough that
\(Q_X(V+w)\) stays away from zero for \(|w|\le2\delta\).
On this compact neighborhood the determinants stay uniformly
positive for all small \(h\), and the explicit determinant functions
and their first two velocity derivatives converge to those of \(U\).
The centered second differences are therefore uniformly bounded by
\(C|w|^2\). This is integrable against the stable kernel at zero,
since \(\sigma<2\).

On \(|w|>\delta\), positive-matrix order gives
\[
 0<F_h(X,V\pm w)\le U(X,V\pm w).
\]
The center values \(F_h(X,V)\) are uniformly bounded. It remains
to check
\[
 \int_{|w|>\delta}
 |Q_X(V+w)|^{-\beta}|w|^{-m-\sigma}\,dw<\infty.
\]
Decompose \(w=\ell e+z\), where \(e=X/|X|\) and
\(z\in e^\perp\cap\mathcal H\simeq\mathbb R^n\), and set
\(v_\perp=Q_XV\ne0\).
For \(|z|\ge\delta/2\), integration in \(\ell\) gives at most a
constant times \(|z|^{-n-\sigma}\). The remaining integral has
three harmless regions: near \(z=-v_\perp\), the weight is
\(|z+v_\perp|^{-\beta}\), integrable because \(\beta<n\);
on compact sets away from that point it is bounded; and at infinity
it decays like \(|z|^{-n-\sigma-\beta}\).
For \(|z|<\delta/2\), the restriction \(|w|>\delta\) forces
\(|\ell|\) to be bounded away from zero. Its kernel integral is
bounded uniformly in such \(z\), while
\(|z+v_\perp|^{-\beta}\) is bounded after decreasing \(\delta\)
if necessary. This proves the required integrability.

The same argument handles \(V-w\). Thus dominated convergence
applies to the entire centered generator and yields
\[
 L F_h(X,V)\longrightarrow L U(X,V)\in\mathbb R.
\]
The estimate is at this one fixed configuration. It is not a
uniform estimate as the source itself approaches collinearity.

## 5. The full logarithmic generator ratio stays bounded there

At the selected configuration \(S>0\), \(F_h\to U>0\).
Since \(C_h'\to0\),
\[
 \frac{\partial_hF_h}{F_h}
   =-\frac\beta2\operatorname{tr}[(S+C_h)^{-1}C_h']
       \longrightarrow0.
\]
Physical transport gives \(TS=JS+SJ^\top\), with
\(J=\bigl(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\bigr)\).
Consequently
\[
 \frac{TF_h}{F_h}
 \longrightarrow-\frac\beta2
     \operatorname{tr}[S^{-1}(JS+SJ^\top)]
 =-\beta\operatorname{tr}J=0.
\]
Equivalently \(T\Delta=0\), so \(TU=0\).
The preceding generator convergence now shows that
\[
 \frac{(G+\partial_h)F_h}{F_h}
       \longrightarrow \frac{LU}{U}\in\mathbb R.
\]
It is therefore bounded in absolute value by some finite \(C_*\)
for all sufficiently small \(h\). This proves the load-bearing
ANO1.2 assertion.

## 6. Natural normalization and the general scalar contradiction

The natural choice
\[
 K_h=(\det C_h)^{\beta/2}F_h
\]
satisfies \(0<K_h\le1\), but its scalar logarithmic derivative is
\[
 \partial_h\log(\det C_h)^{\beta/2}
       =\frac{\beta(a+1)}h.
\]
Since the scalar is constant in the state variables,
\[
 \frac{(G+\partial_h)K_h}{K_h}
       =\frac{\beta(a+1)}h+O(1)>0
\]
at the fixed noncollinear configuration for all small \(h\).
The sign is the one appropriate to increasing age \(h_0+t\).
It cannot be reversed by invoking GPA's remaining-time identity.

Now suppose a positive \(C^1\) function \(b\) meets both conditions
in ANO3. Uniform boundedness evaluated at the realizable coincident
state \(S=0\) gives
\[
 b(h)\le C(\det C_h)^{\beta/2}
          =C' h^{\beta(a+1)}\longrightarrow0.
\]
At the fixed noncollinear state, the asserted generator sign gives
\[
 \frac{b'(h)}{b(h)}
       \le-\frac{(G+\partial_h)F_h}{F_h}\le C_*.
\]
Integrating from \(h\) to a fixed small \(h_*\) yields
\[
 b(h)\ge b(h_*)e^{-C_*(h_*-h)}
          \ge b(h_*)e^{-C_*h_*}>0,
\]
contradicting the required limit. No monotonicity, power-law
ansatz, or lower derivative bound on \(b\) is used.
Scaling the single noncollinear configuration once puts it in a
fixed bounded region without affecting this contradiction.

## 7. Verdict and limits

The frozen source needs no repair. It excludes every positive
\(C^1\) state-independent scalar that would both bound coincident-start
storage uniformly down to age zero and preserve the pointwise
increasing-age supermartingale sign at all configurations.
The proof uses two configurations with different small-age behavior,
not a uniform asymptotic assertion over all states.

It does not negate PSM's unnormalized supermartingale, QRB's paid
aging budget, a state-dependent normalization, a stopping/selection
construction with a separately paid cost, or a nonlocal entropy.
No solution or target regularity obstruction is claimed.
