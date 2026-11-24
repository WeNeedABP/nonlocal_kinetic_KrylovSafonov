# A mixed-power gray complement supplies a genuine quadratic amplitude credit

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **MQC38**, version 1.
Status: proved scalar comparison and static full-tail calibration;
independent audit requested. It is not a general mixed-power reserve.

## 1. The exact scalar receiver comparison

Let k>0, c=(k+1)/k, 0<r<1, m=2/r>2, and 0<t<=1. Put f=t/c.
For native receiving value one and a constant old output decision f,
the exact scalar QSE receiver value is

    Q_const(t)=c min_(x>=0)
       {r f^(2-m)x^m+(1-r)f^2+k(1-x)^2}.            (1)

Then

    k(1-t)^2 (m-2)/(k+m-1)
                  <=Q_const(t)-1<=k(1-t)^2.         (2)

This is uniform in t, including arbitrarily small 1-t.

To prove it, call the minimized expression L(x). Its derivative at
x=f is -2k(1-t); its derivative at x=1/c is nonnegative. Its unique
minimum x_* therefore lies in [f,1/c]. On that entire interval,

    L''(x)=2(m-1)f^(2-m)x^(m-2)+2k
                                      >=2(k+m-1).

Strong convexity gives

    L(f)-min L<=k^2(1-t)^2/(k+m-1).

Since cL(f)-1=k(1-t)^2, multiplication by c and ck=k+1 give the
lower bound in (2). The upper bound is the trial x=f. The same
derivative monotonicity gives

    0<=x_*-f<=k(1-t)/(k+m-1).                        (3)

Thus, when rk tends to zero, the actual receiver tracks the lowered
output decision with relative error O(rk), uniformly in its amplitude.
This is a finite receiving statement, not a local Hessian assertion.

## 2. A two-sheet mixed-power configuration

Fix the two-sheet geometry of NPC38,
`reserve_near_parallel_positive_complement_current.md`,
exact blob `94e77d41bdaacee6776376c8de942e4a1ed769cf`. The rare
source is 0, the common source is a, and a.L is nonzero. Use

    Gamma=pI, k=p^(-a0), 0<a0<1/2,
    w_0=1/k, w_1=1-1/k,
    b_0=delta chi, b_g=sqrt(1-delta^2 chi^2),
    delta^2=p^u, u>0, t=sqrt(1-delta^2).

The original small-amplitude slot b_0 has exponent p. The positive
gray complement b_g instead has exponent

    r=pk,   m_g=2/r.                                (4)

Both use the same observer covariance, original prior, and quadratic
source penalty k. The complement has values t and one at the rare
and common sources, respectively; it stays one on the entire common
physical sheet. The original rare field has its true far collar.
The partition b_0^2+b_g^2=1 holds globally. No source-feasible temporal
history is asserted.

As p tends to zero, rk=pk^2 tends to zero. The complement's exact
canonical source amplitudes obey the same minimum and maximum
principle as NPC38:

    t/c<=s_g(z)<=1/c

at every receiver. The proof is independent of the choice of exponent.

## 3. The old sources and a true incoming annulus

The normalized likelihood-ratio formula in NPC38 remains exact
with m_g replacing m. Its adverse factor is now at most
exp(C delta^2/r), while the observer Gaussian overlap is
exp(-c|a|^2/p). Since delta^2 p/r=delta^2/k tends to zero,
the latter still dominates, together with every fixed polynomial
derivative factor. Thus at both original sources, and on a fixed
physical neighborhood of each,

    s_g=v_g/c+O(exp(-c1/p)),
    Psi_g=v_g^2+O(exp(-c1/p)),
    pi_g=2v_g+O(exp(-c1/p)).                          (5)

Their first two physical derivatives relative to the constant native
plateaus are exponentially small. This repeats NPC38's exact
Gaussian-affinity calculation, with a smaller negative-power exponent;
it does not infer a new history or replace the actual source optimizer.

Choose a fixed physical mark

    h_*=-|a|^2/(a.L).

At the common-sheet receiver z=a+h_*L, its projection on a equals
the projection of the rare source 0. Therefore the distribution of
the two-source Gaussian likelihood ratio under K_(pI)(.-z) equals
its distribution at the rare source. On a sufficiently small fixed
interval I around h_*, the same affinity estimate is uniform.
It gives for the actual complement's old Gaussian functions

    B_g(a+hL)=s_g(0)^(2-m_g)[1+O(exp(-c2/p))],
    J_g(a+hL)=s_g(0)^2+O(exp(-c2/p)),   h in I.       (6)

The true native receiving value is one at every one of these marks,
because the whole common physical sheet has b_0=0 and b_g=1.
There is no artificial change of native receiving height.

Equations (5)--(6), QSE stationarity and the strict scalar minimum
reduce the actual receiving raw test to (1), with an exponentially
small error. The value error is controlled by substituting the
actual and constant-case minimizers into the two objectives; their
power contributions are bounded by r k and their source amplitudes
by one. The relative B error and absolute J error in (6) therefore
remain exponentially small. Since delta^2 is a fixed power of p,
these errors are negligible relative to k delta^4.

Consequently (2) gives uniformly for h in I

    P_g(a,hL)/(k delta^4) ->1/4.                     (7)

The native material increment is zero there. The same conclusion
can be seen directly in the true QSE receiving square:
the old source is 1/c+O(exp(-c/p)), while (3) puts the receiver at
t/c+O(rk(1-t))+O(exp(-c/p)). Hence

    c k[(b_g'-s_g')-(b_g-s_g)]^2
                            =(1+o(1))k delta^4/4.   (8)

This is the literal positive receiving square, not a refitted
receiver or an independently spent decision reserve.

## 4. The annular credit survives full stable integration

QSE's Euler gap gives Psi_g(z')>=b_g(z')^2 for every true receiver.
At either original source, (5) therefore implies globally

    P_g(z_j,hL)
      >=|b_g(z_j+hL)-b_g(z_j)|^2-C exp(-c1/p)
      >=-C exp(-c1/p).                               (9)

This all-mark bound is not integrated through zero by itself.
On a fixed neighborhood of zero, pair the signs and use the
exponentially small local second derivatives from (5). Outside
that neighborhood, the stable mark measure is finite and (9) applies.
Thus the full negative part costs at most C exp(-c3/p).

For any original even row with a positive lower bound a_floor and
a fixed finite upper bound, the common-source interval I in (7)
has a fixed positive stable mass. The opposite marks in -I cost
at most the exponentially small amount in (9). Since w_1 tends
to one, all physical tails retained,

    Physical_gray >=c(a,L,sigma,a_floor)k delta^4
                                      -C exp(-c3/p). (10)

This is an auxiliary positive static calibration. It does not
bound the other slot's selected rough-row current or compare the
sum to its complete mixed-power covariance copy.

## 5. The associated gray-error scaling, explicitly heuristic

In this family the original small slot's desired enhanced Fisher
amount at Gamma=pI is proportional to delta^2 k^(sigma/2).
The actual complement credit (10) is proportional to k delta^4.
Writing d=delta^2 and beta=sigma/2, the elementary optimization

    sup_(d>=0){A d k^beta-B k d^2}
                             =A^2 k^(2beta-1)/(4B)  (11)

suggests the correct scale of a remaining gray defect. If a bad
population of total mass G carries this comparison, rescaling the
observer to the proposed pk covariance changes this scale to
G k^(beta-1)/(T-t), which has a vanishing k factor for every beta<1.

Equation (11) is an exact scalar optimization; its interpretation
as a general mixed-power current estimate is UNPROVED. General
priors, arbitrary feature geometry, source-dependent rows and the
actual source constraints still need their own inequality. This
note proves the finite-family receiving mechanism that makes such
a correction plausible, rather than claiming the correction itself.
