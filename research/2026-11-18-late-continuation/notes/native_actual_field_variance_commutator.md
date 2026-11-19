# The actual-field variance primitive and its surviving commutator

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NPC31**, version 1.
Status: exact actual-law identity and paid field-change remainder.
It removes the moving-posterior derivative from a canonical variational
functional, but does not assign a sign to NPR27.

## 1. An actual-field conditional variance

Use NPR31 v2's original common law, feature h, true receivers, and TKH
observer. Put f=clip_[0,1] W, and define, on the same live weighted prior,

\[
 P=S_r(h\mu),\quad U=S_r(h f\mu),\quad R=S_r(h f^2\mu),
 \qquad v=U/P,
\]
\[
 {\cal V}_f=\int(R-U^2/P)\,dy
            =\int h f^2d\mu-\int P v^2dy .           \tag{NPC1}
\]

Here S_r uses the free chart Xi_r. The original-bit Brier energy E
satisfies

\[
 |{\cal V}_f-E|
 \le4\sum_i\int h|f-i|d\mu_i
 \le C\alpha+o_j(1).                                 \tag{NPC2}
\]

Indeed |f^2-I|<=2|f-I| and both U/P and P_1/P lie in [0,1].
Thus this primitive has the same positive coarse and vanishing fine
faces as NPR, with no new density assumption.

For fixed y its first variation in the actual latent measure is
G_r h(f-v(y))^2, between zero and G_r h. Literal receiving losses
therefore have the same bounded secant payment as the Brier energy.

## 2. The posterior derivative cancels by an exact envelope identity

Let

\[
 b(t,z)=\int G_r(y-\Xi_rz)v(t,y)dy,\qquad
 c(t,z)=\int G_r(y-\Xi_rz)v(t,y)^2dy.
\]

Then V_f=int h[f^2-2fb+c]dmu. At every classical time,

\[
 \int h\,d\mu\int 2G_r(v-f)\,\partial_t v\,dy
                         =2\int(Pv-U)\partial_t v\,dy=0.       \tag{NPC3}
\]

The same identity holds under time regularization on a positive floor.
It is an exact envelope cancellation, not an estimate that a moving
posterior is small. Consequently the canonical quadratic primitive
does remove the previously isolated int P v dv term. What remains is
the full material/mark derivative of this same functional.

## 3. Freeze the present field label only inside an explicitly defined term

At one time keep the source value f(z) fixed while applying a physical
mark to h and the observer. Define the resulting auxiliary current

\[
\begin{split}
 {\cal C}_f={}&
 \int d\mu(z)\int (f(z)-v(y))^2
 \big\{G_r\,{\cal B}h
       +h[L_qG_r-\partial_r^{\rm shape}G_r]\\
 &\hspace{43mm}+\int q\,\delta h\,\delta G_r\,\nu(dw)\big\}dy .
\end{split}                                                   \tag{NPC4}
\]

The notation is local in physical time, with positive finite-variation
parts of Bh understood as measures. This is not a claim that f is
frozen on the physical law: its actual change is accounted for in the
next displayed formula.

The exact generator product rule and NPC3 give

\[
 d{\cal V}_f={\cal C}_f\,dt+d{\cal R}_f-dD_{\rm box}^{h,f}.        \tag{NPC5}
\]

At a fixed classical stage the absolutely continuous part of the
remainder is the sum of

\[
\begin{split}
 &\int d\mu\int G_r
       [\,2h(f-v){\cal B}f+h\Gamma_q(f)\,]\,dy,\\
 &\int d\mu\int G_r\int q\,\delta h
       [\,2(f-v)\delta f+(\delta f)^2\,]\,\nu(dw)\,dy,\\
 &\int d\mu\int\!\int q\,\delta G_r\,h'
       [\,2(f-v)\delta f+(\delta f)^2\,]\,\nu(dw)\,dy .
\end{split}                                                   \tag{NPC6}
\]

Here Gamma_q(f)=int q(delta f)^2nu, h' and f' are the actual full
receiving fields, and the f-v factors are source values. The signed
finite-variation part of Bf is inserted with the same first multiplier.
To check the last line, expand exactly

\[
 \delta[h(f-v)^2]
 =(f-v)^2\delta h+
 h'[\,2(f-v)\delta f+(\delta f)^2\,].
\]

This keeps the distinction between the frozen label in C_f and the
true receiver in R_f explicit.

## 4. Every actual-field-change remainder is small

Let epsilon=C alpha+o_j(1) be the CPB clipped drift/bracket budget.
NWM31 gives E[M^h]_H<=1 on the literal-stopped feature. Since
0<=h,h',f,v<=1, the first two lines of NPC6 have total variation at
most C(epsilon+sqrt(epsilon)).

For the final line use TKH's actual L1 translation estimate

\[
 \|\delta G_r\|_1\le C\min(1,|w|r^{-1/\sigma}).
\]

The part quadratic in delta f is bounded by C epsilon. Cauchy on the
same physical source and full marks bounds its linear part at time t
by C sqrt(a_f(t)/r), with int a_f<=epsilon. Therefore

\[
 \|{\cal R}_f\|_{\rm TV([0,T-r_f])}
 \le C\big[\epsilon+\sqrt\epsilon+
                  \sqrt{\epsilon(1+\log(H/r_f))}\big].
 \tag{NPC7}
\]

This vanishes on every fixed polynomial floor in the prescribed
j-then-alpha order. In particular NPC5 requires no auxiliary own-error
stop and no bound on an unweighted time derivative of v.

The exact box receipt remains bounded by the true receiving h mass.
The same full receiving h which appears in NPC6 is used before this
loss is removed.

## 5. What the frozen-field current actually contains

Define

\[
 N^w=S_r(q_w h\mu),\quad N_f^w=S_r(q_w h f\mu),\qquad
 {\cal W}_f^w=N_f^w-vN^w
             =P\operatorname{Cov}(f,q_w\mid Y).
 \tag{NPC8}
\]

The physical observer part of C_f has the exact paired decomposition

\[
 J_{q,f}
 =\iint N^w(\delta_wv)^2\,dy\,\nu(dw)
       +\iint\delta_w{\cal W}_f^w\,\delta_wv\,dy\,\nu(dw).
 \tag{NPC9}
\]

The feature source/cross and the exact observer copy in NPC4 must
still be added. Thus eliminating the moving posterior derivative
has not eliminated the coefficient covariance. It has represented it
as the same nonlocal conditional-covariance commutator, now for the
actual field rather than an immutable bit.

One can apply the power Fenchel identity at each present source label
f(z), but its receiving test then keeps this label frozen:
int G_r(y-Xi(z+w))(f(z)-v(y))^2dy. Replacing it by the test with f(z+w)
would reintroduce exactly NPC6 and cannot be done silently.
Moreover, for an interior f(z) in (0,1), |f(z)-v| can vanish at an
output, so NPR's binary endpoint ratio estimate cannot simply be
copied to this continuous label. NPR's already proved original-bit
square is the safe retained positive term; NPC5 is an equivalent
actual-field interface, not an extra independent reservoir.

## 6. A limitation of changing only the scalar primitive

For a C^2 convex scalar Phi, the corresponding conditional Jensen gap is

\[
 {\cal V}_{\Phi,f}
 =\int h\Phi(f)d\mu-\int P\Phi(v)dy.
\]

Its first variation at a source is the Bregman test
Phi(f)-Phi(v)-Phi'(v)(f-v), and its moving-posterior derivative cancels
for the same reason as NPC3. For a small output increment delta v,
the first-order physical term is exactly

\[
 -\Phi''(v)\,P\operatorname{Cov}(f,q_w\mid Y)\,\delta v .          \tag{NPC10}
\]

Consequently no choice of scalar primitive can algebraically eliminate
this term for all conditional priors and coefficient labels while
retaining a nonzero Jensen gap: that would require Phi''=0, and an
affine Phi has zero gap. This is a statement about the attempted
universal cancellation, not a native-law counterexample. A non-affine
choice may still supply useful additional inequalities or potentials.

NPC3--10 establish the precise gain and limit of the primitive route.
The outstanding step remains a native estimate of the spatial/transport
commutator, for example the version in NVD31, against NPR's one retained
deformed square and its genuine curvature source.

Frozen sources:
NPR31 v2 6701e4b48e0e6bda299adf99c30bd9d35faebad4;
NWM31 v1 77184c92f9ec892109f0d6d02dad40fe85767b7f;
NVD31 v1 de5cf1d6db48b46dd2d807d38bf1e5f4b926fad6;
CPB v2 9c264371414cff9e6206dfe9c9abb6c36147c00d;
TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c.

