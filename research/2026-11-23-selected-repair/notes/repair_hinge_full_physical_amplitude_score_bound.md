# A full physical hinge-current bound with the exact derivative amplitude

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HPS37**.
Status: proved auxiliary full-mark physical-current estimate;
independent audit requested. The removed covariance copy remains
outside this estimate. No propagation or target conclusion is claimed.

## 1. Fixed setting and scope

Use HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, and the actual-law
source HSL37, `potential_joint_hinge_actual_slo_law.md`, exact
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`. These complete sources
were read. Their RTO/SLO antecedents and matching inherited audits
are recorded in HCC. The estimate below does not need raw optimality;
it holds for each feasible full even row on that same actual law.

At one positive observation age let K be the centered RTO Gaussian,
with covariance Gamma and current physical jump map L_t satisfying

    L_t^T Gamma^(-1)L_t=kappa^2 I_d.

For source z and output y set e=y-z and

    xi=kappa^(-1)L_t^T Gamma^(-1)e.                      (P1)

Use the old HCC decision theta(y), the actual nonnegative heights
h_i=f_i+u, and

    p_i(z,y)=(1-h_i(z)/L-s_i theta(y))_+,
    s_0=1, s_1=-1, 0<=p_i<=2.

The actual row is even, a<=q(z,w)<=b, and obeys

    A_q h_i+delta_src J_i<=-eta.

Only the unweighted Gaussian kernel occurs. The claimed inequality
is for the COMPLETE physical contribution with the decision frozen
by its Euler equation, including its actual material height current.
It is not an estimate for a passive filtered carrier.

## 2. A finite scalar inequality retaining every receiver

Let 0<=p<=2 and x_+,x_-<=2; there is no lower bound on x_+ or x_-.
Let B>=0, A real, and r_+=exp(-B+A), r_-=exp(-B-A). Define

    T=r_+(x_+)_+^2+r_-(x_-)_+^2
                            +2p^2-2p(x_++x_-).         (P2)

There is a numerical C such that

    T>=-C p min(A^2+B,1).                              (P3)

If p=0, T is nonnegative. For p>0 put v_+=(x_+)_+ and
v_-=(x_-)_+. Since x_++x_-<=v_++v_-, completing both squares gives

    T>=r_+(v_+-p/r_+)^2+r_-(v_--p/r_-)^2
                                      +p^2(2-1/r_+-1/r_-)
      >=-2p^2[exp(B)cosh(A)-1].                        (P4)

When A^2+B<=1, exp(B)cosh(A)-1<=C(A^2+B), and p^2<=2p.
For all A,B, the positive receiving terms in P2 and x_++x_-<=4
give T>=-8p. Combining these two bounds proves P3. In particular
the full, possibly very negative, raw receiving hinges cause no
dependence on H or on a classical derivative bound.

The more precise lower bound

    T>=-min(2p^2[exp(B)cosh(A)-1],8p)                   (P5)

is also retained. P3 sacrifices the extra small-amplitude square
in P5 to obtain the first-power derivative amplitude used below.

## 3. Exact source completion before the scalar bound

Keep theta(y) fixed in this section; the receiving kernel is shifted
instead of translating the output decision. For one source slot i,
write

    x=1-h_i(z)/L-s_i theta(y), p=x_+,
    x_+=1-h_i(z+L_t w)/L-s_i theta(y),
    x_-=1-h_i(z-L_t w)/L-s_i theta(y).

Because h_i at every receiver is nonnegative and |theta|<=1,
both raw x_+,x_- are at most two. Let K_+=K(e-L_t w) and
K_-=K(e+L_t w). The exact Gaussian ratios are

    K_+/K=exp(-B+A), K_-/K=exp(-B-A),
    B=kappa^2|w|^2/2, A=kappa w.xi.                    (P6)

The material height derivative is -2p Yh_i/L. Add and subtract
the full actual action L_q h_i, BEFORE making any negative-part
estimate. The complete physical current is exactly

    Physical_current(q)
      =-(2/L)int mu(dz)int K(e)sum_i p_i A_q h_i dy
        +(1/2)sum_i int mu(dz)int K(e)dy int q(z,w)
          {r_+(x_+)_+^2+r_-(x_-)_+^2-2p_i^2
                         -2p_i[(x_+-x)+(x_--x)]}nu(dw). (P7)

For an active sender p_i>0 one has x=p_i, so the braces are P2.
For an inactive sender p_i=0, its braces are simply the two
nonnegative true receiving squares. This proves that P3 applies
to every slot without suppressing an inactive-source birth.

The source term in P7 retains its full favorable lower bound

    (2/L)int mu(dz)int K(e)sum_i p_i(eta+delta_src J_i)dy. (P8)

In particular no fraction of delta_src J_i was spent in proving
P3, and no source constraint from a different row was used.

## 4. All stable marks and the exact score power

Equation P6 implies

    A^2+B<=kappa^2|w|^2(1+|xi|^2).

The full stable radial integral, including all large marks, is

    int min(kappa^2|w|^2(1+|xi|^2),1)nu(dw)
                               =C_(d,sigma) kappa^sigma
                                             (1+|xi|^2)^(sigma/2). (P9)

Here 0<sigma<2 ensures integrability at zero, and sigma>0 ensures
integrability at infinity. Use q<=b only after the nonnegative
receiving/source terms have been completed in P7. Equations
P3 and P7--P9 give the claimed estimate

    Physical_current(q)
      >=(2/L)int mu(dz)int K(e)sum_i p_i(eta+delta_src J_i)dy
        -C_(d,sigma)b kappa^sigma
             int mu(dz)int K(e)sum_i p_i(1+|xi|^2)^(sigma/2)dy. (P10)

All constants in P10 are independent of H, the prior, the classical
stage and the controlled annulus. No gradient of theta or height
field was estimated by a structural constant. The identity is
first used with honest finite annuli and then the complete current
and nonnegative source terms are passed using HCC's full-mark
justification. The negative majorant P9 is explicitly integrable.

P10 may be averaged over the actual independent observer because
it holds at each positive covariance. This statement retains the
correlation of p_i, xi and kappa. It does not factor that correlation
or assert that the averaged hinge derivative mass is covariance
monotone. On a fixed positive-age band all terms are legitimate;
any estimate toward the singular face must keep their exact weights.

## 5. Why the first-power amplitude is useful and what it costs

The coefficient of J_i in P10 is exactly the old hinge derivative
weight K p_i. HCC's Euler equation makes its two label masses equal
at each output. Thus the positive source term and the negative score
term can be represented on the same balanced opposite-label pair,
without the fixed-filter Brier mismatch between a, a^2 and a
posterior squared decision probability.

The score power in the error is genuinely sigma. If a separate
native receiver estimate costs a factor R^sigma on |xi|<=R, then
absorbing this P10 error on that central region requires an available
logarithmic geometric gain of order at least L R^(2sigma).
One cannot replace this requirement by L R^sigma without a new
estimate. The remaining Gaussian-noise tail under that choice has
the schematic scale exp[-c(log(1/age)/L)^(1/sigma)], rather than
exp[-c(log(1/age)/L)^(2/sigma)]. This paragraph records the explicit
power cost only; no native receiver theorem is invoked here.

## 6. The observer copy is still a separate complete term

The full derivative is P10 PLUS HCC's actual removed covariance
copy, equivalently the last two terms in HCC H15. Its favorable
adaptation is retained, but P10 does not pay its negative part.
In particular P10 cannot be called a full entropy propagation
estimate. Replacing the copy by zero, or replacing the joint floor
by a pure decision reserve contradicted by HCC H18, would be an
unjustified additional step.

The result supplies a uniform, actual-source, all-tail physical
current bound whose amplitude matches the new balanced source
pair. It leaves both an improved score/copy comparison and the
resulting unrestricted closing estimate open.
