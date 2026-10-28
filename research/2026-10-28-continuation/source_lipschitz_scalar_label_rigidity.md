# Local scalar-phase label exclusion at Lipschitz regularity

Date: 2026-10-28. Author: `/root/source_geometry`.
Status: positive extension of MCL; independent audit requested.
Input MCL source: counter_ac_moving_label_rigidity.md, frozen blob
363d01128a03d183d9a48e0c1bc6c0f41b3305c1, independently reconstructed in
counter_ac_moving_label_rigidity_source_audit.md.

## LSL1. Statement

Under MCL1's actual stable kinetic-law hypotheses, in ANY dimension,
there is no nonempty open spacetime set U on which

    I=g(phi(t,X_t)), dt times P-a.e. while (t,X_t) in U,  (LSL1.1)

with g:R->{0,1} Borel and phi:U->R LOCALLY LIPSCHITZ.
The initial tag has both probabilities positive. No spatial occupation
density is assumed. This extends MCL's C1 phase premise to Lipschitz
phases with arbitrary nonsmooth gradients.

## LSL2. Find one ballistic segment with a first-order phase gap

If phi is constant on some nonempty open ball compactly contained in U,
MCL4's direct full-support contradiction already applies to that ball.
Otherwise choose a ball B compactly contained in U on which phi is
Lipschitz and nonconstant. Its weak gradient cannot vanish almost
everywhere, since that would make the continuous representative
constant on the connected ball. Rademacher's theorem therefore gives
an interior differentiability point z_*=(s,x_*) with Dphi(z_*)!=0.

Choose a finite v_* in R^d so that

    d_*=partial_t phi(z_*)+v_*.grad_x phi(z_*) !=0.

Every nonzero spacetime covector is nonzero on at least one vector
of the form (1,v); this includes a pure time covector. Differentiability
at the ONE base point gives, as h decreases to zero,

    phi(s+h,x_*+h v_*)-phi(s,x_*)=h d_*+o(h).        (LSL2.1)

No continuity of the gradient and no derivative identity along the
rest of the ballistic segment are needed. Choose h small enough that
the segment and a fixed surrounding margin lie in B and the absolute
endpoint gap Delta_h is at least |d_*|h/2.

## LSL3. Pay endpoint perturbations and the actual source tube

Let L be a Lipschitz constant of phi on B. Choose fixed positive
constants epsilon_0,epsilon_1 so small that

    L(epsilon_0+2epsilon_1)<|d_*|/16.

At time s use the phase box

    |X_s-x_*|<epsilon_0 h,
    |V_s-v_*|<epsilon_1.

Under each initially tagged law this box has positive probability by
TFS1.2. Conditional on the entire past, the actual short-time increment
bound in MCL3 gives

    P(sup_(s<=r<=s+h)|V_r-V_s|>epsilon_1 | F_s)
                                      <=C h epsilon_1^(-sigma).

Decrease h so that this bound is less than 1/2. This choice is compatible
with LSL2 because epsilon_0 and epsilon_1 are fixed independently of h.
On the retained positive-probability event, the spatial error from the
ballistic reference is at most epsilon_0 h+2epsilon_1 h throughout
the interval. Consequently both endpoint phase errors are at most
|d_*|h/16, and the entire path stays in B after one further harmless
small-h choice.

Let J be the middle third of the interval between the two reference
endpoint phase values. Its length is Delta_h/3>=|d_*|h/6. The endpoint
error bounds are smaller than Delta_h/3, so the actual phase endpoints
still enclose J for every retained path. This same J works for both
initial tags, without conditioning either actual generator on its
future tube event.

## LSL4. Lipschitz composition supplies exactly the required null-image property

For every retained path the spacetime curve r->(r,X_r) is absolutely
continuous and stays in the ball on which phi is Lipschitz. Therefore

    y(r)=phi(r,X_r)

is absolutely continuous. Its continuous image contains J, and the
local actual-label identity holds for almost every r on almost every
retained path. MCL2's elementary null-image argument now gives

    g=i Lebesgue-a.e. on J

for each tag i separately. The two assertions contradict |J|>0.
This proves LSL1.

## LSL5. Exact remaining threshold

The result permits arbitrary Borel one-variable classifiers and
arbitrary locally Lipschitz scalar spacetime coordinates. It includes
piecewise smooth Lipschitz coordinates and is local on one open patch.
It does not supply a scalar-coordinate factorization for an arbitrary
Borel label chi(t,x).

The mass CDF under an ordinary L1 occupation is only W^{1,1} with a
cone bound in general. TCT gives a continuous such CDF with all-time
AC spatial marginals whose trace on one smooth transverse line is
singular. Thus replacing the Lipschitz premise here by that mass-CDF
regularity would require a new argument using the observed population
and/or actual persistent infinite activity. The present proof does
not make that substitution.
