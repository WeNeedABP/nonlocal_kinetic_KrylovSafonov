# Diagonal near-perfect writing and a boundary for coercive risk potentials

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **DPW26**, version 1.
Status: a scoped actual-law obstruction, assembled from the inherited XVW
write and the current VSA observation. The complete target remains open.

**There is no fixed positive future buffer and no future spatial reward
in this construction.** The terminal decoder is a microscopic velocity
function at a shrinking time. The result below is therefore not a native
fixed-gap counterfamily, a failure of actual communication at a fixed
scale, or a counterexample to the requested interior Hölder estimate.

XVW already proves arbitrarily accurate finite-stage full-kernel writes.
VFW26 specialized this to a fixed positive drop of the revealed Gaussian
velocity-variance risk. The additional point here is to choose the
observation scale *after each finite code*, so that this same risk tends
to zero. No bound on code complexity or on decoder derivatives uniform
in the accuracy is used. This tests uniformly coercive signed potentials,
not only a direct residual-current bound.

## 1. Fixed structural tuple and finite code inputs

Fix dimension one, an order
\[
 1<\sigma<2,
\]
and fixed strict stable bounds \(0<\lambda<\Lambda\). Write
\(\nu(dw)=c_\sigma|w|^{-1-\sigma}dw\). The normalization of
\(c_\sigma\) is fixed throughout. Put
\[
 g(v)=c_g\langle v\rangle^{-1-\sigma},\qquad
 \eta(v)=Z^{-1}g(v)^2.
\]
The actual law below has \(X'=V\) and the canonical natural generator
with increment row \(Q=qg(v+w)/g(v)\). Changing the transport sign in
XVW has no effect on its stopped-core estimate or on the argument below.

Let \(e_j\downarrow0\), for instance \(e_j=2^{-j}\). XVW1--3 supplies,
for each fixed \(j\), two smooth-base, increment-even periodic rows
\(b_j^0(z,w),b_j^1(z,w)\) with the same bounds \([\lambda,\Lambda]\),
and a smooth \(2\pi\)-periodic function \(h_j\in[0,1]\). Each row has
the full constant stable baseline and only finitely many nonconstant
annuli. Their torus semigroups \(P_{j,s}^i\) satisfy, for a finite time
\(T_j>0\) chosen after the code,
\[
 \sup_z P_{j,T_j}^i|h_j-i|(z)\le e_j/8,
 \qquad i=0,1.                                      \tag{DPW1}
\]
Indeed XVW chooses almost disjoint translated invariant probabilities,
approximates their classifier by a smooth function, and then uses the
uniform-in-starting-phase reset mixing estimate. All finite-stage
\(C^2\) semigroup test bounds on \([0,T_j]\) are finite. They, \(T_j\),
and \(\|h_j'\|_\infty\) may grow without any asserted rate.

## 2. One actual natural row and smooth product births

Choose two fixed smooth compactly supported probability densities
\(f_0,f_1\) on the real line with disjoint supports, and smooth cutoffs
\(\chi_0,\chi_1\in[0,1]\) of disjoint supports, equal to one on fixed
neighborhoods of the respective supports of \(f_i\). Fix
\[
 \frac1\sigma<a<1,
 \qquad \ell=\epsilon^a,
 \qquad t_{j,\epsilon}=T_j\ell^\sigma .               \tag{DPW2}
\]
With any fixed \(a_0\in[\lambda,\Lambda]\), define the ONE common row
\[
 q_{j,\epsilon}(x,v,w)
 =\sum_{i=0}^1\chi_i(x/\epsilon)
       b_j^i(v/\ell,w/\ell)
  +\bigl(1-\chi_0(x/\epsilon)-\chi_1(x/\epsilon)\bigr)a_0.
                                                               \tag{DPW3}
\]
It is increment-even, smooth in the base variables at every fixed
\((j,\epsilon)\), and has the same fixed full stable bounds. The annular
mark boundaries may be Borel, as in XVW. All physical tails remain.
The original additive-small-jump plus finite-annulus construction and
its positive ground transform construct the actual natural law. No
conditioning on a future decoder or on survival is used.

Start with equal color probabilities, with
\[
 X_0/\epsilon\mid I=i\ \sim f_i,
 \qquad V_0\sim\eta\quad\hbox{independently}.          \tag{DPW4}
\]
These are smooth spatial product births with the full common Student
receiver. The immutable bit \(I\) is measurable from the original
position because the two supports are disjoint.

Uniformly over these original rows, the usual full Student estimates
give \(|L_qg|\le Cg\), a uniformly bounded natural large-jump rate,
and a fixed genuine reset rate \(a_*>0\) such that
\[
 a_*\eta(v+w)\,dw\le Q(x,v,w)\nu(dw).                \tag{DPW5}
\]
The exact ground identity for \(1/g\), localization, and Gronwall give
\[
 \sup_{j,\epsilon}\sup_{s\le1}E|V_s|\le C.
                                                               \tag{DPW6}
\]
Here \(\int\eta/g=Z^{-1}\int g<\infty\) and
\(\sup_v |v|g(v)<\infty\). In particular, for each fixed \(j\),
\[
 E\sup_{s\le t_{j,\epsilon}}
       \left|\frac{X_s-X_0}{\epsilon}\right|
 \le C T_j\epsilon^{a\sigma-1}\longrightarrow0.      \tag{DPW7}
\]
This includes the full initial velocity distribution, not a zero or
cutoff velocity surrogate.

## 3. Transfer of each fixed torus code, including all ground tails

For a smooth periodic test \(\phi\), the scaled natural generator equals
the scaled original generator plus
\[
 \mathcal E_\ell\phi(x,v)
 =\int \widetilde q_{j,\epsilon}(x,v,z)
   [\phi(v/\ell+z)-\phi(v/\ell)]
   \left[\frac{g(v+\ell z)}{g(v)}-1\right]\nu(dz),   \tag{DPW8}
\]
where \(\widetilde q\) is DPW3 evaluated at physical mark \(\ell z\).
This is the complete absolutely convergent correction to the original
paired generator; there is no additional unrecorded drift.

For \(\ell|z|\le1\), the relative ground difference is at most
\(C\ell|z|\), uniformly in \(v\). Splitting at \(|z|=1\) bounds this
part by
\[
 C\ell\|\phi\|_{C^2}
 \left(\int_0^1r^{1-\sigma}dr+
             \int_1^{1/\ell}r^{-\sigma}dr\right)
 \le C_\sigma\ell\|\phi\|_{C^2}.
\]
For \(|z|>1/\ell\), changing back to the physical mark and using both
the full natural and original large-jump rates bounds the remainder
by \(C\ell^\sigma\|\phi\|_\infty\). Consequently
\[
 \|\mathcal E_\ell\phi\|_\infty
                 \le C_\sigma\ell\|\phi\|_{C^2}.     \tag{DPW9}
\]
The restriction \(\sigma>1\) is used explicitly in the second radial
integral. No large receiving tail has been removed.

Apply the actual smooth-test formula on rescaled time to
\(P_{j,T_j-s}^i h_j(V_{\ell^\sigma s}/\ell)\), conditional on the
original color. Inside its spatial core the original part is exactly
the \(i\)-th torus generator. Outside the core its paired-test
discrepancy is bounded by a finite fixed-stage \(C^2\) norm. DPW7 and
DPW9 therefore give
\[
 E\bigl|h_j(V_{t_{j,\epsilon}}/\ell)-I\bigr|
 \le e_j/8+C_j\bigl(\epsilon^a+
                              \epsilon^{a\sigma-1}\bigr).       \tag{DPW10}
\]
All factors involving \(T_j\) and the torus test derivatives are in
the finite constant \(C_j\). The initial phase need not be Haar:
DPW1 is uniform at every phase, so it applies directly to the full
Student initial receiver. This avoids a separate wrapped-phase limit.

## 4. The exact VSA observation resolves each fixed code

Use a fixed strictly positive Student spatial density \(k\), and observe
\[
 Y=X+\epsilon Z_x,\qquad Z=V+\sqrt b\,N,
 \qquad b\sim{\rm Uniform}(0,B_\epsilon),
 \qquad B_\epsilon=\beta\epsilon^2,
 \quad\beta=\kappa_0 a_*^2>0.                       \tag{DPW11}
\]
The variance \(b\) is revealed; the two noises are independent of the
actual law. Let \(\bar r_{j,\epsilon}(t)\) be the averaged optimal
binary squared risk for this same observation. At birth, the velocity
observation is independent of \(I,Y\). With
\(d_i=k*f_i\),
\[
 \bar r_{j,\epsilon}(0)=r_*
 :=\frac12\int\frac{d_0(y)d_1(y)}{d_0(y)+d_1(y)}\,dy>0.         \tag{DPW12}
\]
The constant is independent of \(j,\epsilon\). Positivity follows
from strict positivity of both convolutions; finiteness follows from
the probability normalization.

The observer may use \(h_j(Z/\ell)\), ignoring \(Y\) if convenient.
Since \(0\le h_j\le1\), the mean value theorem and Gaussian second
moment give
\[
 \bar r_{j,\epsilon}(t_{j,\epsilon})
 \le 2E|h_j(V_{t_{j,\epsilon}}/\ell)-I|
       +\|h_j'\|_\infty^2 B_\epsilon/\ell^2.          \tag{DPW13}
\]
The last term is \(\beta\|h_j'\|_\infty^2
\epsilon^{2(1-a)}\), which tends to zero for each fixed code. Thus
the order of choices is legitimate: choose code, decoder, and \(T_j\)
first, then choose \(\epsilon_j\downarrow0\) sufficiently small that
every error in DPW10 and DPW13 is at most a fixed multiple of \(e_j\),
and \(t_j:=T_j\epsilon_j^{a\sigma}\to0\). In particular,
\[
 \boxed{\qquad
  \bar r_j(0)=r_*>0,
  \qquad \bar r_j(t_j)\longrightarrow0,
  \qquad t_j\longrightarrow0 .
 \qquad}                                                       \tag{DPW14}
\]
The same decoder estimate works for any revealed positive variance
law with \(E b\le C\epsilon_j^2\). Uniform averaging is retained
here for the exact VSA source/transport ledger.

There is also a genuine short-horizon harmonic field:
\(U_j(s,X_s,V_s)=E[h_j(V_{t_j}/\ell_j)\mid\mathcal F_s]\).
Conditional Jensen gives
\[
 \sup_{s\le t_j}E|U_j(s)-I|
 \le E|h_j(V_{t_j}/\ell_j)-I|\longrightarrow0.
\]
Its martingale quadratic variation has expectation at most the same
terminal error, since \(I\) is measurable at birth. In the fixed smooth
finite-stage models this is the full natural carré energy, by the
ordinary localized martingale identity. This does not extend the field
through a fixed future buffer or change its velocity terminal reward
into the required native spatial reward.

## 5. Residual current and the exact potential boundary

DPW5 is the same true constant-rate self-reset used by VSA. Keep its
literal source \(\Pi\mu\), and subtract that marked reset only once
from the full natural generator. With observation scales fixed on
each physical interval, VSA gives
\[
 \int_0^{t_j}(\bar T_j+\bar S_j)\,dt\le C t_j,
\]
where the currents use reverse physical-time orientation. Its complete
ledger and DPW14 imply
\[
 \liminf_{j\to\infty}
  \int_0^{t_j}\bar C_j^{\rm res}\,dt\ge r_*>0.        \tag{DPW15}
\]
The signed current can equivalently be defined by first restricting
\(b\ge b_0>0\) and then passing \(b_0\downarrow0\) in the complete
ledger, exactly as in VFW24. All physical marks remain. Thus this is
an actual same-row/source statement, not a frozen posterior example.

Here is a precise obstruction to a generic signed-potential strategy.
There cannot exist, uniformly for ALL of the preceding actual models,
nonnegative absolutely continuous potentials \(F_j\) with structural
constants \(0<c\le C<\infty\), satisfying
\[
 c\bar r_j(t)\le F_j(t)\le C\bar r_j(t),             \tag{DPW16}
\]
and the reverse differential inequality
\[
 -F_j'(t)\le A_j(t)\omega(F_j(t))+E_j(t),
 \quad A_j,E_j\ge0,
 \quad\sup_j\int_0^{t_j}A_j\,dt<\infty,
 \quad\int_0^{t_j}E_j\,dt\longrightarrow0,            \tag{DPW17}
\]
where \(\omega\) is one continuous nondecreasing Osgood modulus:
\(\omega(0)=0\) and \(\int_{0+}dr/\omega(r)=\infty\).

For completeness, put \(f_j(s)=F_j(t_j-s)\) and
\(d_j=F_j(t_j)+\int E_j\to0\). The integral form of DPW17 gives
\(f_j(s)\le d_j+\int_0^s A_j(t_j-r)\omega(f_j(r))dr\).
Osgood comparison with the clock \(\int A_j\), uniformly bounded,
forces \(F_j(0)\to0\). This contradicts \(F_j(0)\ge c r_*\).
The same conclusion holds if DPW16 is replaced by just the required
birth lower bound and terminal vanishing, together with the conditions
needed for that scalar comparison. For a pointwise uniformly bounded
clock and bounded potentials, even a merely locally bounded modulus
is excluded by direct integration over \(t_j\to0\).

This does **not** exclude a signed correction that retains nonvanishing
microscopic velocity storage on the terminal face, an unbounded clock
that records the write, or an estimate using the missing fixed-gap
native spatial future premise. Those alternatives fail the explicitly
stated potential hypotheses. In particular, the result does not close
or negate the actual native communication problem.

## 6. Provenance and exact remaining action

Complete sources read for this derivation:

- XVW1--5,
  ../../legacy-root/notes/2026-10-26b/spatial_to_velocity_full_kernel_write_20261026b.md,
  blob `8ffe8ae0b42bb625c41d5dd6ddc4844e228ff194`, and its full audit
  `0f4dbe891e6059a5d47ffdf5d79afb33ec62ff10`. Arbitrary-accuracy actual
  writing and its shrinking-horizon limitation are inherited.
- VFW26 v1,
  challenge_product_born_fast_write_tests_velocity_variance_potentials.md,
  blob `2cb94ce690245288a030beade13c8c5ea1bd4d82`. Its full natural
  ground-rescaling estimate, genuine product receiver, and exact VSA
  current specialization are used, with finite-code constants retained.
- VSA26 v1,
  challenge_velocity_noise_average_and_actual_self_reset_transport_bound.md,
  blob `00dcd96b05902b1d29efdff39286fe677b237974`. The transport/self-reset
  sign and the revealed-variance convention are unchanged.

The parent asked for the potential boundary, and /root/challenge_geometry
suggested the diagonal \(\ell=\epsilon^a\), \(1/\sigma<a<1\), after
each finite XVW code. The author reconstructed the exact sources, used
uniform-in-phase mixing to avoid a wrapped-Haar premise, and retained
smooth spatial product births and the complete natural tails.

The next target-facing action remains to exploit the SAME field's fixed
future spatial reward and the actual source chronology. A universal
potential for arbitrary shrinking velocity-terminal fields would ask
for a statement contradicted by DPW14--17.
