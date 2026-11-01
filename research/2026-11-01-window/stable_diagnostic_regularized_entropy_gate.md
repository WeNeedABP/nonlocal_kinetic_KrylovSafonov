# Regularized entropy preserves the physical gate and pays the coarse heat tail

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: auxiliary proof; independent audit requested. This does not
pay the two-time tilted/current-prior heat-loss difference.

## REG1. One convex functional with no small-ratio singularity

For the original old/recent pair `(m,n)`, let `r=n/m>=0` and use

    psi(r)=(1+r)log(1+r)-r,
    F_psi(m,n)=integral m psi(r).

This is precisely `H(m,n+m)-mass(n)` for logarithmic H. Its heat
loss, Bregman remainder and direct heat production are therefore
the logarithmic quantities of the AUGMENTED pair `(m,n+m)`; the
subtracted mass is affine and unchanged by common heat.

The elementary bounds

    -r<=psi(r)-r log r<=1                              (REG1)

hold for r>=0 with the continuous convention at zero. To see the
upper bound, write the difference plus r as
`log(1+r)+r log(1+1/r)<=r+1`; its nonnegativity gives the lower bound.
Consequently, if old/recent masses are uniformly bounded,

    -mass(n)<=F_psi-H(m,n)<=mass(m).                    (REG2)

Thus every entropy divergence in RDG, including on its complete-clock
labeled space, survives this regularization with only a bounded
additive change. Also `psi>=0`, `psi(0)=0`, and

    psi'(r)=log(1+r),
    psi(r)-r psi'(r)=log(1+r)-r<=0,
    r psi'(r)>=psi(r).                                (REG3)

The physical current changes; no comparison with its unregularized
signed value is asserted.

## REG2. Exact physical transport and source terms

Use the actual RDG physical equations, first at positive common
observation width,

    partial_t m+div_x J_m=c_m+S_all,
    partial_t n+div_x J_n=c_n+(S_tr-n)/h,
    0<=n<=m/h.

The regularized transport production is exactly

    P_psi=integral (J_n-r J_m).grad_x log(1+r).          (REG4)

Indeed differentiate the perspective and integrate both divergence
terms by parts, using the two derivatives in REG3. The numerator
flux is unchanged, but its scalar gradient is `grad log(1+r)`, not
`grad log r`. The fixed rational current representation therefore
uses the same `Z_n-r Z_m` as RDG with that new gradient.

The collision contribution is

    C_psi=integral log(1+r)c_n
                       +[log(1+r)-r]c_m.              (REG5)

The source/death contribution is

    (1/h)integral(S_tr-n)log(1+r)
                  +integral S_all[log(1+r)-r].         (REG6)

The positive whole-source term is NONPOSITIVE by REG3. The recent
death satisfies `n log(1+r)>=m psi(r)`. Thus the integrated balance
gives

    d_t F_psi<=P_psi+C_psi
                     +(1/h)integral S_tr log(1+r)-F_psi/h. (REG7)

Treating the functional as psi of the ORIGINAL pair is essential.
If one writes a separate equation for n+m, its extra old source and
m/h terms must recombine into REG6; there is no additional unpaid
positive source after that exact recombination.

## REG3. The RDG gate survives on the same actual law

Under RDG's fixed upper-q reduction and rational velocity observation,
the componentwise bounds `|c_n|<=C_R n`, `|c_m|<=C_R m` imply

    |C_psi|<=C_R mass(n)[1+log(1+1/h)].                 (REG8)

Here `log(1+r)<=log(1+1/h)` and
`|log(1+r)-r|<=r`. Unlike the unregularized logarithm, this estimate
needs no separate negative-log term.

At exact base observation, retain RDG's actual carrier E, source
domination `S_tr,R<=C_R 1_E m_R`, and escape `N_h(E)<=C h+o(h)`.
For every fixed `0<theta<1`, `log(1+r)<=C_theta r^theta`, so Holder
on the SAME old/source measures gives

    integral S_tr,R log(1+r)<=C_(R,theta) h^theta+o(1). (REG9)

This is also valid on the complete non-A-clock-labeled space after
averaging the actual conditional measures, exactly as in RDG6.
No conditional escape estimate for each separate clock is needed.

If recent population initially vanishes, F_psi(0)=0. The terminal
F_psi is nonnegative and may be discarded with its favorable sign.
Integrating REG7, then using REG8--9, gives

    D_psi(h,0)<=h P_psi(h,*)
                    +C_R[h^theta+h(1+log(1+1/h))]+o(1), (REG10)

where `D_psi` is the spacetime F_psi and the star denotes removal
of spatial blur at FIXED h. At fixed h, the ratio cap makes psi and
log(1+r) bounded continuous on the relevant interval. The same
conditional-expectation approximation and actual source domination
as RDG justify those ordered limits.

For a retained non-A clock, its physical event entropy changes must
also be kept. Apply RDG/RAC's predictable-weight jump bound to the
augmented recent weight `Z_h+G`, whose mass is still structurally
bounded; subtracting mass(Z_h) changes no non-A event increment.
The summable upper-q clock budget pays the resulting signed jump
sum by O(1), hence O(h) in REG10. No continuous clock-range entropy
term is silently inserted. This is the same finite-activity passage
and summable reconstruction used by RDG, now with augmented weights.

REG2 and RDG's actual source-escape argument imply

    D_psi(h,0)->infinity,
    h P_psi(h,*)->infinity.                            (REG11)

Thus an upper bound `P_psi(h,*)<=C/h` would still contradict the
singular-source package. This is a new exact current gate, not an
inequality between P_psi and the original signed current.

## REG4. A spatial-blur-uniform coarse tail for the augmented logarithm

Let `a=1+r`, with `1<=a<=1+C`, and let H denote logarithmic entropy
of `(m,ma)`. For ANY common Gaussian heat direction and q>0, its
direct entropy production is

    J_q=integral m(dx)G_q[D_log(a(x)||a(.))](x),
    D_log(u||v)=u log(u/v)-u+v.

Because v>=1,

    D_log(u||v)<=u log u+v.

Consequently, writing `M=mass(m)`, `N=mass(n)`,

    0<=J_q<=H(m,n+m)+(1+C)M
           <=(M+N)log(1+C)+(1+C)M.                    (REG12)

This bound is uniform in q, the heat direction, the prior, spatial
observation width, and all retained labels. Therefore

    J_(Q,infinity)
       <=Q^(-alpha)/alpha *
                      [(M+N)log(1+C)+(1+C)M].          (REG13)

For the physical ratio cap `C=1/h`, uniformly bounded M,N make this
`O_Q(1/h)` for h<=1. No spatial derivative or lower bound on the
ORIGINAL r was used; the lower bound is exactly the augmentation.

## REG5. Consequence for the rank-one ODG inequality, and its limit

At each fixed positive observation width, the posterior-KL domain
lemma in `stable_diagnostic_observation_finite_energy.md` supplies
finite original quadratic jump energy in every fixed rank-one phase
direction. ODG's logarithmic theorem therefore applies to the
augmented pair and hence to F_psi.

Combining ODG10 with REG13 proves the actual finite-upper-q static
inequality

    B_psi,(0,Q)>=delta_alpha L_psi,(0,Q)-C_Q/h           (REG14)

whenever the old/recent masses obey the stated structural bounds.
The coarse term is uniform in the spatial blur and heat direction.
One may integrate over a finite direction measure or bounded physical
time band with its exact constants. The heat covariance rescaling
and physical clock intensity factors must be retained.

REG14 is a rigorously paid static gain at the regularized gate. It
does NOT by itself control the two-time heat-loss difference. In the
actual moving-clock identity, the current-time negative Bregman term
combines with the linear heat term to give current-velocity heat
loss, whereas the terminal edge has tilted heat loss at an earlier
actual prior. Their exact comparison remains open. No algebraic
static gain may be counted twice after that cancellation.
