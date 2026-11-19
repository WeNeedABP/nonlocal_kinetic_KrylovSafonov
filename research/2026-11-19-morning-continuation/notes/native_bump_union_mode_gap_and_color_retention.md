# A common bump-union system and its paid mode-color changes

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **BPU32**, version 1.
Status: exact native union/source algebra and conditional common-law
retention theorem; independent audit requested. The common-kernel
construction and communication estimate are separately identified.

This extends BPM32 at ORIGINAL spatial coordinates. Its source does
not silently turn two color-dependent projected drifts into one
common law. The algebra specifies exactly what a genuine common
mode law must retain and what each change of low active color costs.

## 1. Fixed native fields, positive shift, and velocity balls

Use the original nonnegative classical fields h_(i,j) from ZBU32 at
a fixed alpha, with their common original comparison row k_j and
source bound A_j. Their full original tails and the literal source
exit remain prescribed. Fix a finite family of velocity balls B_k
whose CLOSED supports are pairwise disjoint. The balls must lie
inside the original source-valid velocity box; this holds for all
large j at each fixed choice. Define the bumps psi_k, constants C_k,
and positive c_kl as in BPM32,
`native_velocity_bump_ratio_positive_system.md`, exact blob
`007a622276bde25c03554d27a083e2320602782a`.

Fix eta>0 before the classical/native limits, and put

    m_(i,k)(t,x)=inf_(v in B_k)[h_(i,j)(t,x,v)+eta]/psi_k(v),
    m_k(t,x)=min_(i=0,1) m_(i,k)(t,x).                (BPU1)

At a true union winner (i,v), with psi=psi_k(v),

    h_(i,j)(t,x,v)+eta=m_k psi,   eta<=m_k psi,
    h_(i,j)(t,x,u)+eta>=m_k psi_k(u) for all u.        (BPU2)

The original spatial coordinate is x throughout. The positive shift
ensures an attained interior velocity minimum and gives
1/psi<=m_k/eta. Its birth contribution is retained below; eta is
not declared free.

Define the complete original support gap

    e_(i,k)(u)=h_(i,j)(t,x,u)+eta-m_k psi_k(u)>=0,
    g_(i,k)(w)=e_(i,k)(v+w)+e_(i,k)(v-w),

and the nonnegative mode receiving gap

    Delta_(i;k,l)(t,x)=m_(i,l)(t,x)-m_l(t,x)>=0.      (BPU3)

The latter compares two RATIO minima at the receiving mode. It is
not renamed as one literal physical receiving value. Its payment
comes from the full original receiving integral in BPM15.

## 2. Exact common-union source decomposition

A lower test for m_k at an active union branch is also a lower
test for that branch m_(i,k). The proof of BPM15 with H+eta in
place of H+1 gives, at the original winner,

    D_v m_k +sum_(l!=k)c_kl m_(i,l) +R_(i,k)
                    <=(A_j/eta+C_k)m_k,             (BPU4)

where D_v=partial_t+v.grad_x in the lower-test/active-branch sense,
and one may keep exactly

    R_(i,k)=(lambda/(4psi))A_(h_i,j)(t,x,v)
                  +(lambda/(8psi))int g_(i,k)(w)nu(dw)>=0.
                                                               (BPU5)

All original sender and receiving quantities use the SAME h_(i,j).
The original comparison row at this sender is still k_j. Choosing
the active branch does not change that original PDE tangent.

Choose actual mode rates a_kl=c_kl/2 and write

    (Q_a m)_k=sum_(l!=k)a_kl(m_l-m_k),
    q_k=sum_(l!=k)a_kl.

The algebraic identity

    sum c_kl m_(i,l)
     =(Q_a m)_k
       +sum a_kl Delta_(i;k,l)
       +sum a_kl m_(i,l)+q_k m_k                    (BPU6)

therefore yields

    D_v m_k+(Q_a m)_k+R_(i,k)
       +sum a_kl Delta_(i;k,l)+sum a_kl m_(i,l)
             <=(A_j/eta+C_k-q_k)m_k
             <=C_* m_k,                             (BPU7)
    C_*=A_j/eta+max_k C_k.

Thus a genuine common mode experiment can pay BOTH the mode
reselection gap and a positive original-color receiving-height
budget. Neither is obtained by discarding an adverse source term.
Only a diagonal nonnegative q_k m_k was omitted in the final upper
bound.

## 3. What is required of a genuine common mode law

The needed state is physical time, ORIGINAL position X, and a mode
K. Between mode jumps, its speed must be a true active union
velocity in B_K, or a rigorously constructed relaxed active-contact
law whose source ledger was proved BEFORE averaging contacts.
The mode clocks have the fixed rates a_kl and do not see the
immutable entrance bit. The spatial transition kernel, too, must
be one common selected kernel for all births.

In particular, taking a joint tagged weak limit of finite-mesh
Euler paths does not by itself establish this last assertion.
Its limiting Young-measure choice among tied contacts could depend
on the tag at the same physical state. A common allowed contact
set is not the same as a common kernel. A source-preserving
semiflow/Markov selection, or a communication argument kept at the
finite-mesh common kernels with its approximation errors, can
address that issue. Receiving is constructing the fixed-stage
source-preserving selection separately.

The conclusions in Sections 4--6 are CONDITIONAL on such an actual
common kernel, with BPU7 holding as a conditional source inequality
on every live subinterval. They are not a new martingale-problem
existence claim. No common-kernel passage through the later native
limit is assumed.

Use the honest ORIGINAL spatial source exit, with every fixed
velocity ball inside the original velocity source region. Position
is continuous in this auxiliary mode experiment. At a mode jump,
the actual new potential is m_l(t,X), and all prewinner original
receiving values in BPU3--7 remain in the budget. If an additional
height stop is imposed, a jump crossing that height keeps its
actual postjump value.

## 4. Actual source and realized mode-gap budgets

Let B_0 be the actual mean entrance m value, and tau the honest
source exit. From BPU7 and the original nonnegative costs, Gronwall
gives the stopped source bound

    E m_(K_(t wedge tau))(t wedge tau,X_(t wedge tau))
     +E integral_0^(t wedge tau)
          [R_(I_s,K_s)+sum_l a_(K_s,l)Delta_(I_s;K_s,l)
                           +sum_l a_(K_s,l)m_(I_s,l)]ds
          <= B_0 exp(C_* t)=:S(t).                  (BPU8)

Here I_s denotes the active source color chosen by the actual
union law; it is not the immutable entrance bit supplied to the
coefficient. A relaxed selection averages the displayed costs
over its actual contact distribution, as established by its own
source construction.

Positive compensation for the fixed mode clocks yields

    E sum_(mode jumps s<=t wedge tau)
          Delta_(I_(s-);K_(s-),K_s)(s,X_s)
       =E integral_0^(t wedge tau)sum_l
          a_(K_s,l)Delta_(I_s;K_s,l)(s,X_s)ds
       <=S(t).                                      (BPU9)

The analogous total actual precolor receiving-height sum is also
paid by BPU8. This is the full coarse-mode receiver quantity of
BPU3; it does not assert an identity with individual stable marks.

The exponential source supermartingale also gives

    P(sup_(s<=t wedge tau)m_(K_s)(s,X_s)>=H)<=S(t)/H. (BPU10)

All these statements retain the original source exit probability
separately when used for a full-horizon assertion.

## 5. Native sharp separation pays a low color change at a mode jump

Write L_l=-log(2r_l), and take radii with 2r_l<1. At any fixed
live original position x, let v_i be a minimizer of m_(i,l).
Both velocities belong to B_l, so their original same-time
kinetic distance is EXACTLY their velocity distance and is at
most 2r_l. ZBU's raw-barrier inequality and the exact unit sharp
modulus imply

    h_(0,j)(t,x,v_0)+h_(1,j)(t,x,v_1)
       >=[1-exp(-alpha L_l)-2delta_j]/alpha-2c_0.     (BPU11)

No low-height assumption is needed for this algebraic inequality.
The fixed balls and live original spatial points lie in the
classical approximation box for all sufficiently large j. The
complete cutoff fields are still used in the source, and the
sharp comparison is used only at these valid original points.

Since h_i+eta=m_(i,l)psi_l(v_i)<=m_(i,l), BPU11 gives

    m_(0,l)+m_(1,l)
       >=[1-exp(-alpha L_l)-2delta_j]/alpha-2c_0+2eta.
                                                               (BPU12)

Consequently, if m_l<=H and its active color changes from a
precolor i to 1-i at the mode jump, then

    Delta_(i;k,l)=m_(i,l)-m_(1-i,l)
       >=[1-exp(-alpha L_l)-2delta_j]/alpha
                                -2c_0+2eta-2H
       =:gamma_(l,alpha,j).                          (BPU13)

In particular the precolor receiving minimum m_(i,l) need NOT
be low for this estimate. That is useful: the entire receiving
penalty is paid before low-color selection is made.

If gamma_(l,alpha,j)>0, at most one separate ratio minimum at mode
l can be <=H. At a fixed mode, the two classical ratio minima
are continuous. Therefore a continuous change of active color
forces a height at least H; a low tie is impossible. This includes
velocity-contact ties within one color without assuming uniqueness
of the minimizing velocity.

Let gamma_min be the minimum over the finitely many modes. At an
own anchor whose velocity is the center of its entrance ball,

    m_(own,k)(0,x_own)<=eta+o_j(1).

If eta<H and gamma_min>0, the unique low active color at that
entrance is its immutable tag. Combining BPU9--10 gives the
full pre-exit retention estimate

    P(high height or a low active-color change by T wedge tau)
              <=S(T)[1/H+1/gamma_min].               (BPU14)

The strict original source comparison is only used while live.
Add P(tau<=T) for a retained-tag statement at the full horizon.
An exit or high postjump value has not been replaced by a low
native surrogate.

## 6. Parameter order and the honest remaining comparison

At fixed balls, eta and T, take j to infinity at fixed alpha in
the original classical order, then alpha down to zero. The gap
converges to

    gamma_*=min_l L_l-2c_0+2eta-2H.                  (BPU15)

Choose the radii so this is positive. The source coefficient has
the explicit fixed-ball cost

    C_*=A_*/eta+C_psi max_l r_l^(-sigma).

For an own-anchor mixture, B_0<=eta+o_j(1). If A_*>0, choosing
eta=A_*T BEFORE those limits gives the useful displayed scale

    S(T)<=A_*T exp[1+C_psi T max_l r_l^(-sigma)]+o_j(1).
                                                               (BPU16)

This is a genuine O(T) budget at fixed balls and sufficiently small
T. The added eta was paid at birth, and the factor A_*/eta was
paid in the source. No zero-birth source-free law is claimed.
If A_*=0 one may instead keep its simpler separate eta dependence.

There is still a quantitative cycle in an attempted overlap proof:
small ball radii increase the color gap only logarithmically but
increase the source rate as r^(-sigma). Transitions to velocity
balls far away also have the explicit small c_kl from BPM13.
For unit spatial anchor separation, neither effect can be omitted.

For two initial-tag marginals, a common spatial/mode receiving
component of mass m_comm would contradict low-color uniqueness
once its mass exceeds the sum of their two actual BPU14 errors
and original exit errors. A bare positive overlap with unspecified
dependence on the balls, source height and time is insufficient.

Alternatively, a qualitative native-limit common-capacity theorem
could use the exact source-paid gap and full original finite fibers
without this cap estimate. Such a theorem remains to be proved.
The note supplies the common-union algebra and its exact costs;
it supplies neither a generic density premise nor a target theorem.

## 7. Provenance

BPM32 at the frozen blob in Section 1 supplies the multiplicative
velocity bump, original lower tests, full-tail curvature/gap reserve
and disjoint-ball positive coupling. ZBU32 at
`13364903477669cc33c67f721b252a011b191c57`, with matching audit
`8cdb95cbcb92dc3cb72bc585b2434829d8358900`, supplies the legal native
fields, exact unit modulus, original common row, and true exits.
The source and review of ZBU were read in full.

The new algebra here is BPU6: it preserves both a common mode
generator and a source-paid original-color reselection gap. The
native lower bound BPU13 is at the exact same original spatial
coordinate and has no spatial prox displacement. Actual common
kernel selection and communication remain separately reviewable
mathematical obligations.
