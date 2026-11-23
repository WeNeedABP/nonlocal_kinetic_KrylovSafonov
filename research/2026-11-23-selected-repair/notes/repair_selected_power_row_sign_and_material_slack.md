# Actual raw optimality removes every adverse completed up-curvature excess

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **SPS37**.
Status: proved finite-annulus actual-optimizer sign and exact material
slack identities. The selected negative-curvature price remains open.

## 1. Exact same-law inputs

Read KHG37, exact `81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`,
with audit `49862a489bc5e4fa561a80753da877da69617e29`, and
PHR37, exact `c3e6befa130e3be442f415fcbaa1b2b8af151597`.
This is an application to the DECLARED power objective's actual
raw optimizer. The proof itself applies to any objective with
nonnegative active material price pi and the same single active
curvature constraint. It does not replace the actual raw coefficient
by only its colored or completed portion.

Fix one actual source and finite annulus E. Let dm=nu/2,

    d(w)=delta_w^2 f_i,
    A(w)=the FULL covariance-averaged RAW second difference,
    pi>=0,
    V(c)=max_(0<=r<=Q, int_E r d dm<=c) int_E r A dm.

Use the strict feasible actual-prior comparison from KHG. Its
attained finite raw dual multiplier is lambda>=0. Put

    g=A-lambda d,       rho=pi+lambda>=pi,
    s=c-int_E r_* d dm>=0,                              (S1)

where r_* is an actual primal optimizer. KKT gives

    r_*=Q on {g>0}, r_*=0 on {g<0},
    0<=r_*<=Q on {g=0},      lambda s=0.                 (S2)

All signs here are after the original observer average. The row
does not depend on its revealed covariance realization.

## 2. The actual up-curvature excess has a definite sign

On {d>=0}, if r_*>0 then g>=0 by S2. Therefore the FULL
completed coefficient obeys

    A+pi d=g+rho d>=0,
    r_*(A+pi d)>=rho r_* d>=0.                           (S3)

This includes d=0 and partially selected threshold marks. Thus
the actual completed excess on positive height curvature has no
negative part, even when its separate passive-base and colored
pieces have opposite signs.

At a common H plateau the material price is zero and the source
constraints are automatic. Its unconstrained actual raw optimum
selects only nonnegative A, so the same conclusion holds there.
This does not change the actual curvature in any source constraint
or full-J ledger.

In particular an arbitrary-row calibration in which q-a is placed
on a mark with d>=0 and A+pi d<0 cannot be the actual optimizer:
then A<0 and decreasing that excess improves both its raw objective
and its source feasibility. This statement excludes that mechanism
from the selected excess only. It says nothing about the constant
background, the actual copy, or an adverse d<0 branch.

## 3. Exact selected down-sector and material slack

On {d<0}, the same coefficient is

    A+pi d=g-rho|d|.

Since r_*g=Q g_+ on every mark, the entire completed selected
excess has the exact decomposition

    int_E r_*(A+pi d)dm
       =Q int_E g_+dm+rho int_(d>=0)r_* d dm
                              -rho int_(d<0)r_*|d|dm.    (S4)

The remaining possible negative term is thus entirely on negative
actual height curvature. It still has the full shifted price rho.
Positivity on the up sector does not make this down price small.

Retain the source slack s from S1. An exact algebraic identity is

    pi s+int_E r_*(A+pi d)dm=pi c+V(c).                  (S5)

Equivalently, using lambda s=0,

    pi c+V(c)=rho c+Q int_E g_+dm.                       (S6)

This is the same signed material residual as the true raw dual.
The slack pi s is favorable and must not be dropped before a
different bound on the selected down capacity is used. When c<0,
the term pi c in S5 remains negative. The lower bound rho>=pi
alone does not pay it.

For the power source convention
c=C_s+eta-Yf_i-aL_1 f_i-delta J_i, the actual material source is

    -pi A_(q_*)f_i
       =pi[delta J_i-C_s-eta]+pi s.                    (S7)

Consequently the exact active-source contribution to the full
current, apart from its constant joint floor and literal copy, is
pi[delta J_i-C_s-eta]+pi c+V(c). Equations S5--S7 are another
way to recover PHR's complete current; they do not create an
additional source reserve.

## 4. Feasible comparisons and high-/low-dual scope

KHG's fixed reference gives

    c>=-Q_0 N_-+eta+2kappa_h J_i,
    N_-=int_(E,d<0)|d|dm.                               (S8)

Since the actual raw value is nondecreasing in c and pi>=0,
the function pi c+V(c) is nondecreasing in c. Thus S8 can be
used as the worst feasible right-hand side for a lower-bound
comparison, but it does not change the actual selected law.

Writing E_-=int_(E,d<0)(A)_-dm, the exact dual gives

    pi c+V(c)
       >=[lambda(Q-Q_0)-pi Q_0]N_-
          +(pi+lambda)(eta+2kappa_h J_i)-Q E_-.           (S9)

Here (A+lambda|d|)_+>=lambda|d|-(A)_- was used only
on d<0. Hence when lambda>=pi Q_0/(Q-Q_0), the first term
is nonnegative. The remaining E_- is the negative part of the
FULL actual raw coefficient. PHR's colored Cp estimate alone
does not bound it; its passive-base term must still be retained
or paid by a separate argument.

On the low-dual branch, S2 gives A>=-lambda|d| on selected
negative-curvature marks, but this does not imply
A>=pi|d|. Thus the actual threshold can suppress a large raw
loss while leaving an adverse completed material price. No
claim that headroom or a small raw dual alone closes this branch
is made.

The exact KHG gain and PHR positive-receiver credits may be kept
alongside S3--S9 only with a declared allocation. A portion of
the same raw gain cannot be spent twice. The constant stable
joint floor, original source curvature, and optimized finite copy
remain the other available resources on the same actual law.
